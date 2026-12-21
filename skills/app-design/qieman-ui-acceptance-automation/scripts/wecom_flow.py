"""UI 走查报告的企业微信签单与修复单。"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import re
import secrets
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROLE_KEYS = ("ui_designer", "frontend_owner", "qa", "pm")
ISSUE_ID = re.compile(r"^UI-\d{3}-\d{2}$")
SKIP_STATUS = {"needs_review", "待确认", "not_covered", "fixed", "已关闭"}
PRI_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}


def _now():
    return datetime.now(timezone.utc).isoformat()


def _read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _clip(text, limit=500):
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(text or ""))
    text = text.replace("`", "'")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def load_roles(path):
    data = _read_json(path)
    roles = data.get("roles") or {}
    missing = []
    cleaned = {}
    for key in ROLE_KEYS:
        role = roles.get(key) or {}
        name = str(role.get("name") or "").strip()
        userid = str(role.get("userid") or "").strip()
        if not name or not userid:
            missing.append(key)
        if userid and not re.fullmatch(r"[A-Za-z0-9._@-]{1,64}", userid):
            missing.append(key + ".userid")
        cleaned[key] = {"name": name, "userid": userid, "duty": str(role.get("duty") or "")}
    return {
        "max_rounds": max(1, min(int(data.get("max_rounds") or 3), 10)),
        "report_url": str(data.get("report_url") or "").strip(),
        "confirm_base_url": str(data.get("confirm_base_url") or "").rstrip("/"),
        "group_webhook_env": str(data.get("group_webhook_env") or "WECOM_WEBHOOK_GROUP"),
        "designer_webhook_env": str(data.get("designer_webhook_env") or "WECOM_WEBHOOK_DESIGNER"),
        "roles": cleaned,
        "missing": missing,
    }


def flow_path(report_dir):
    return Path(report_dir) / "wecom-flow.json"


def load_flow(report_dir):
    path = flow_path(report_dir)
    if not path.exists():
        return None
    return _read_json(path)


def save_flow(report_dir, flow):
    _write_json(flow_path(report_dir), flow)


def load_report(report_dir):
    report_dir = Path(report_dir)
    summary = _read_json(report_dir / "summary-acceptance.json")
    issues = _read_json(report_dir / "issues.json")
    if not isinstance(issues, list):
        raise RuntimeError("issues.json 必须是数组")
    return summary, issues


def open_issues(issues):
    rows = []
    for item in issues:
        if item.get("status") in SKIP_STATUS:
            continue
        priority = item.get("priority")
        if priority not in PRI_ORDER:
            continue
        issue_id = str(item.get("issue_id") or "")
        if not ISSUE_ID.fullmatch(issue_id):
            continue
        rows.append(item)
    return sorted(rows, key=lambda item: (PRI_ORDER[item["priority"]], item["issue_id"]))


def _counts(issues):
    counts = {key: 0 for key in PRI_ORDER}
    for item in issues:
        counts[item["priority"]] += 1
    return counts


def _mention(role):
    return "<@%s>" % role["userid"]


def _confirm_links(base, token):
    if not base or not token:
        return "", ""
    if not base.startswith(("http://", "https://")):
        raise RuntimeError("confirm_base_url 必须以 http:// 或 https:// 开头")
    return (
        "%s/confirm?token=%s&result=pass" % (base, token),
        "%s/confirm?token=%s&result=reject" % (base, token),
    )


def signoff_markdown(summary, roles, report_url, round_no, max_rounds, token, confirm_base):
    counts = summary.get("counts") or {}
    pending = summary.get("pending_confirm") or []
    designer = roles["roles"]["ui_designer"]
    pass_url, reject_url = _confirm_links(confirm_base, token)
    lines = [
        "## UI 走查待签单",
        "**需求：** %s" % _clip(summary.get("task_id"), 80),
        "**轮次：** %s / %s" % (round_no, max_rounds),
        "**结论：** %s" % _clip(summary.get("acceptance"), 40),
        "**还原度：** %s" % summary.get("fidelity_score"),
        "**有效问题：** P0 %s / P1 %s / P2 %s / P3 %s" % (
            counts.get("P0", 0), counts.get("P1", 0), counts.get("P2", 0), counts.get("P3", 0)),
        "**待确认：** %s 条，不扣分" % len(pending),
        "",
        _clip(summary.get("reason"), 400),
        "",
        "[查看走查报告](%s)" % report_url,
        "",
        "请签单确认人 %s %s 确认。" % (designer["name"], _mention(designer)),
    ]
    if pass_url:
        lines.append("[确认通过](%s)" % pass_url)
        lines.append("[退回修复](%s)" % reject_url)
    else:
        lines.append("请直接回复「通过」或「不通过」。这条消息只发给签单确认人。")
    text = "\n".join(lines)
    if len(text) > 3500:
        raise RuntimeError("签单消息超过企微长度限制")
    return text


def fix_markdown(summary, order, roles):
    owner = roles["roles"]["frontend_owner"]
    lines = [
        "## UI 修复单 %s" % order["fix_id"],
        "设计师已退回。请项目前端负责人 %s %s 修复。" % (owner["name"], _mention(owner)),
        "**需求：** %s　**轮次：** %s" % (_clip(summary.get("task_id"), 80), order["round"]),
        "**还原度：** %s　**结论：** %s" % (summary.get("fidelity_score"), _clip(summary.get("acceptance"), 40)),
        "",
    ]
    if not order["issues"]:
        lines.append("本轮没有可下发的有效问题。退回原因见验收结论，待确认项不进入修复单。")
    for item in order["issues"]:
        lines.append(
            "- **%s %s** %s / %s：%s。设计值 → 实际值：%s → %s。%s" % (
                item["priority"], item["issue_id"], _clip(item.get("page"), 40),
                _clip(item.get("component"), 40), _clip(item.get("title"), 80),
                _clip(item.get("expected"), 80), _clip(item.get("actual"), 80),
                _clip(item.get("fix") or "按设计稿改回对应参数。", 80))
        )
    pending = summary.get("pending_confirm") or []
    if pending:
        lines.append("")
        lines.append("待确认 %s 条不在本修复单。" % len(pending))
    lines.append("")
    lines.append("修复完成后回复「已修复」并带上问题编号。")
    text = "\n".join(lines)
    return text[:3500]


def archive_markdown(summary, roles, round_no):
    filled = [roles["roles"][key] for key in ROLE_KEYS if roles["roles"][key]["userid"]]
    names = "、".join("%s %s" % (role["name"], _mention(role)) for role in filled)
    return "\n".join([
        "## UI 走查已归档",
        "**需求：** %s" % _clip(summary.get("task_id"), 80),
        "**轮次：** %s" % round_no,
        "**结论：** 通过",
        "**还原度：** %s" % summary.get("fidelity_score"),
        "",
        "签单确认人已确认通过。抄送 %s。" % names,
    ])


def _webhook(roles, env_name):
    value = os.environ.get(env_name, "").strip()
    if not value:
        raise RuntimeError("缺少环境变量 %s" % env_name)
    if "key=" not in value or not value.startswith("https://qyapi.weixin.qq.com/"):
        raise RuntimeError("企微 webhook 格式不正确")
    return value


def _redact(text):
    return re.sub(r"key=[^&\s]+", "key=***", str(text))


def send_markdown(webhook_url, content, dry_run=False):
    payload = {"msgtype": "markdown", "markdown": {"content": content}}
    if dry_run:
        return {"dry_run": True, "bytes": len(content.encode("utf-8"))}
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        webhook_url, data=body, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8") or "{}")
    except Exception as exc:
        raise RuntimeError("企微发送失败：%s" % _redact(exc)) from None
    if result.get("errcode", 0) != 0:
        raise RuntimeError("企微返回错误：%s" % _clip(result.get("errmsg"), 120))
    return {"dry_run": False, "errcode": 0}


def _token():
    return secrets.token_urlsafe(24)


def _same_token(left, right):
    a = str(left or "").encode("utf-8")
    b = str(right or "").encode("utf-8")
    if not a or not b or len(a) != len(b):
        return False
    return hmac.compare_digest(a, b)


def _filled(roles, key):
    role = roles["roles"][key]
    return bool(role["name"] and role["userid"]) and key not in roles["missing"]


def _require_roles(roles, keys, purpose):
    missing = [key for key in keys if not _filled(roles, key)]
    if missing:
        raise RuntimeError("%s缺少角色：%s" % (purpose, "、".join(missing)))


def notify_designer(report_dir, roles, report_url="", dry_run=False, force=False, poster=None):
    _require_roles(roles, ("ui_designer",), "发给签单确认人")
    summary, _issues = load_report(report_dir)
    url = report_url or roles["report_url"]
    if not url.startswith(("http://", "https://")):
        raise RuntimeError("报告链接必须是 http 或 https")
    flow = load_flow(report_dir) or {"round": 1, "history": []}
    if flow.get("state") == "awaiting_designer" and not force:
        raise RuntimeError("设计师确认尚未回写，不能重复发送")
    if flow.get("state") == "passed_archived":
        raise RuntimeError("本单已归档")
    if flow.get("state") == "stopped_max_rounds":
        raise RuntimeError("已达最大轮次")
    round_no = int(flow.get("round") or 1)
    if flow.get("state") == "awaiting_recheck":
        round_no += 1
    if round_no > roles["max_rounds"]:
        flow.update({"state": "stopped_max_rounds", "updated_at": _now()})
        save_flow(report_dir, flow)
        raise RuntimeError("已达最大轮次 %s" % roles["max_rounds"])
    token = _token()
    content = signoff_markdown(
        summary, roles, url, round_no, roles["max_rounds"], token, roles["confirm_base_url"])
    if dry_run:
        return {"state": "preview", "round": round_no, "message": content, "send": {"dry_run": True}}
    send = poster or (lambda text: send_markdown(_webhook(roles, roles["designer_webhook_env"]), text))
    sent = send(content)
    flow.update({
        "task_id": summary.get("task_id"),
        "round": round_no,
        "max_rounds": roles["max_rounds"],
        "state": "awaiting_designer",
        "token_hash": hashlib.sha256(token.encode("utf-8")).hexdigest(),
        "token": token,
        "report_url": url,
        "updated_at": _now(),
        "history": list(flow.get("history") or []) + [{"at": _now(), "event": "notify_designer", "round": round_no}],
    })
    save_flow(report_dir, flow)
    return {"state": flow["state"], "round": round_no, "token": token, "message": content, "send": sent}


def _require_designer_token(flow, token):
    if flow.get("state") != "awaiting_designer":
        raise RuntimeError("当前状态不是待设计师确认")
    if not token or not _same_token(flow.get("token") or "", token):
        raise RuntimeError("确认口令不正确")


def decide(report_dir, roles, result, token, dry_run=False, poster=None):
    if result not in ("pass", "reject"):
        raise RuntimeError("确认结果只能是 pass 或 reject")
    _require_roles(roles, ("ui_designer",), "记录设计师确认")
    if result == "reject":
        _require_roles(roles, ("frontend_owner",), "退回并生成修复单")
    flow = load_flow(report_dir)
    if not flow:
        raise RuntimeError("还没有签单流程")
    _require_designer_token(flow, token)
    summary, issues = load_report(report_dir)
    if result == "pass":
        content = archive_markdown(summary, roles, flow["round"])
        if dry_run:
            return {"state": "preview_pass", "message": content, "send": {"dry_run": True}}
        send = poster or (lambda text: send_markdown(_webhook(roles, roles["group_webhook_env"]), text))
        sent = send(content)
        flow.update({
            "state": "passed_archived",
            "token": "",
            "decision": "pass",
            "updated_at": _now(),
            "history": flow["history"] + [{"at": _now(), "event": "pass", "round": flow["round"]}],
        })
        save_flow(report_dir, flow)
        return {"state": flow["state"], "message": content, "send": sent}
    rows = open_issues(issues)
    order = {
        "fix_id": "FIX-%s-R%s" % (_clip(summary.get("task_id"), 40), flow["round"]),
        "round": flow["round"],
        "issues": [{
            "issue_id": item["issue_id"],
            "priority": item["priority"],
            "page": item.get("page"),
            "component": item.get("component"),
            "title": item.get("title"),
            "expected": item.get("expected"),
            "actual": item.get("actual"),
            "fix": item.get("fix") or item.get("recommendation") or "",
            "figma_node": item.get("figma_node"),
            "status": "待修复",
        } for item in rows],
        "counts": _counts(rows),
    }
    content = fix_markdown(summary, order, roles)
    if dry_run:
        return {"state": "preview_reject", "fix_id": order["fix_id"], "message": content, "send": {"dry_run": True}}
    send = poster or (lambda text: send_markdown(_webhook(roles, roles["group_webhook_env"]), text))
    sent = send(content)
    flow.update({
        "state": "fix_sent",
        "token": "",
        "decision": "reject",
        "fix_order": order,
        "updated_at": _now(),
        "history": flow["history"] + [{"at": _now(), "event": "reject", "round": flow["round"], "fix_id": order["fix_id"]}],
    })
    save_flow(report_dir, flow)
    _write_json(Path(report_dir) / "fix-order.json", order)
    return {"state": flow["state"], "fix_id": order["fix_id"], "message": content, "send": sent}


def mark_fixed(report_dir, roles, actor, issue_ids):
    owner = roles["roles"]["frontend_owner"]
    if actor not in (owner["name"], owner["userid"]):
        raise RuntimeError("只有项目前端负责人可以回写修复完成")
    flow = load_flow(report_dir)
    if not flow or flow.get("state") != "fix_sent":
        raise RuntimeError("当前没有待修复的修复单")
    order = flow["fix_order"]
    known = {item["issue_id"]: item for item in order["issues"]}
    for issue_id in issue_ids:
        if issue_id not in known:
            raise RuntimeError("问题不在本修复单：%s" % issue_id)
        known[issue_id]["status"] = "已修复"
    if all(item["status"] == "已修复" for item in order["issues"]):
        flow["state"] = "awaiting_recheck"
    flow["updated_at"] = _now()
    flow["history"] = flow["history"] + [{"at": _now(), "event": "mark_fixed", "issues": issue_ids}]
    save_flow(report_dir, flow)
    _write_json(Path(report_dir) / "fix-order.json", order)
    return {"state": flow["state"], "open": [item["issue_id"] for item in order["issues"] if item["status"] != "已修复"]}


def _page(title, body):
    def esc(value):
        return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return ("<!DOCTYPE html><meta charset=\"utf-8\"><title>%s</title><p>%s</p>" % (esc(title), esc(body))).encode("utf-8")


def serve(report_dir, roles, host, port):
    if host not in ("127.0.0.1", "localhost"):
        raise RuntimeError("确认服务默认只监听本机。需要对外时再单独评估暴露方式。")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path != "/confirm":
                self.send_response(404)
                self.end_headers()
                return
            query = urllib.parse.parse_qs(parsed.query)
            result = (query.get("result") or [""])[0]
            token = (query.get("token") or [""])[0]
            try:
                out = decide(report_dir, roles, result, token)
                text = "已记录设计师确认。" if out["state"] == "passed_archived" else "已退回并生成修复单。"
                body = _page("已记录", text)
                self.send_response(200)
            except RuntimeError as exc:
                body = _page("未记录", _clip(exc, 80))
                self.send_response(400)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            return

    server = ThreadingHTTPServer((host, port), Handler)
    print(json.dumps({"ok": True, "listen": "%s:%s" % (host, port)}, ensure_ascii=False))
    server.serve_forever()


def build_parser():
    parser = argparse.ArgumentParser(description="UI 走查企微签单")
    parser.add_argument("command", choices=("check-roles", "notify-designer", "decide", "mark-fixed", "status", "serve"))
    parser.add_argument("--roles", required=True)
    parser.add_argument("--report-dir")
    parser.add_argument("--report-url", default="")
    parser.add_argument("--result", choices=("pass", "reject"))
    parser.add_argument("--token", default="")
    parser.add_argument("--by", default="")
    parser.add_argument("--issue", action="append", default=[])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8788)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    roles = load_roles(args.roles)
    if args.command == "check-roles":
        print(json.dumps({"ok": not roles["missing"], "missing": roles["missing"]}, ensure_ascii=False))
        return 0 if not roles["missing"] else 2
    if not args.report_dir:
        raise RuntimeError("需要 --report-dir")
    if args.command == "serve":
        if not args.report_dir:
            raise RuntimeError("需要 --report-dir")
        serve(args.report_dir, roles, args.host, args.port)
        return 0
    if args.command == "notify-designer":
        result = notify_designer(args.report_dir, roles, args.report_url, args.dry_run, args.force)
    elif args.command == "decide":
        result = decide(args.report_dir, roles, args.result, args.token, args.dry_run)
    elif args.command == "mark-fixed":
        result = mark_fixed(args.report_dir, roles, args.by, args.issue)
    else:
        result = load_flow(args.report_dir) or {"state": "none"}
        result.pop("token", None)
        result.pop("token_hash", None)
    public = {key: value for key, value in result.items() if key != "token"}
    print(json.dumps(public, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        raise SystemExit(2)
