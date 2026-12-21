import json
import tempfile
import unittest
from pathlib import Path

import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import wecom_flow as flow


def roles(max_rounds=3):
    return {
        "max_rounds": max_rounds,
        "report_url": "",
        "confirm_base_url": "https://accept.example.com",
        "group_webhook_env": "WECOM_WEBHOOK_GROUP",
        "roles": {
            "ui_designer": {"name": "签单确认人", "userid": "designer.demo", "duty": "签单确认人"},
            "frontend_owner": {"name": "前端负责人", "userid": "frontend.demo", "duty": "项目前端负责人"},
            "qa": {"name": "测试", "userid": "qa.demo", "duty": "测试"},
            "pm": {"name": "产品", "userid": "pm.demo", "duty": "产品"},
        },
        "missing": [],
    }


def write_report(directory):
    summary = {
        "task_id": "demo",
        "acceptance": "不通过",
        "fidelity_score": 19,
        "counts": {"P0": 0, "P1": 1, "P2": 0, "P3": 0},
        "reason": "存在 P1",
        "pending_confirm": ["UI-009-01 待确认，不扣分"],
    }
    issues = [
        {"issue_id": "UI-001-01", "priority": "P1", "status": "new", "page": "活动主页",
         "component": "按钮", "title": "填充不一致", "expected": "#f0f0f0", "actual": "灰渐变", "fix": "改成实色"},
        {"issue_id": "UI-009-01", "priority": "P3", "status": "待确认", "page": "弹窗",
         "component": "弹窗", "title": "未覆盖", "expected": "有稿", "actual": "未打开"},
    ]
    (directory / "summary-acceptance.json").write_text(json.dumps(summary), encoding="utf-8")
    (directory / "issues.json").write_text(json.dumps(issues), encoding="utf-8")


class WecomFlowTests(unittest.TestCase):
    def test_designer_required_to_send(self):
        loaded = flow.load_roles(ROOT / "rules" / "wecom-roles.example.json")
        self.assertNotIn("ui_designer", loaded["missing"])
        self.assertIn("frontend_owner", loaded["missing"])
        with tempfile.TemporaryDirectory() as tmp:
            write_report(Path(tmp))
            preview = flow.notify_designer(tmp, loaded, "https://example.com/report", dry_run=True)
            self.assertEqual(preview["state"], "preview")
            self.assertIn("<@huangcy>", preview["message"])
            loaded["roles"]["ui_designer"]["userid"] = ""
            loaded["missing"].append("ui_designer")
            with self.assertRaises(RuntimeError):
                flow.notify_designer(tmp, loaded, "https://example.com/report", dry_run=True)

    def test_reject_sends_fix_order_without_pending(self):
        sent = []
        with tempfile.TemporaryDirectory() as tmp:
            write_report(Path(tmp))
            notified = flow.notify_designer(tmp, roles(), "https://example.com/report", poster=lambda text: sent.append(text))
            self.assertIn("确认通过", notified["message"])
            self.assertNotIn("UI-009-01", notified["message"])
            decided = flow.decide(tmp, roles(), "reject", notified["token"], poster=lambda text: sent.append(text))
            self.assertEqual(decided["state"], "fix_sent")
            self.assertIn("<@frontend.demo>", decided["message"])
            self.assertIn("UI-001-01", decided["message"])
            self.assertIn("#f0f0f0", decided["message"])
            self.assertIn("待确认 1 条不在本修复单", decided["message"])
            self.assertNotIn("未覆盖", decided["message"])
            order = json.loads((Path(tmp) / "fix-order.json").read_text(encoding="utf-8"))
            self.assertEqual([item["issue_id"] for item in order["issues"]], ["UI-001-01"])

    def test_only_designer_token_can_pass_and_frontend_marks_fix(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_report(Path(tmp))
            notified = flow.notify_designer(tmp, roles(), "https://example.com/report", poster=lambda text: None)
            with self.assertRaises(RuntimeError):
                flow.decide(tmp, roles(), "pass", "wrong-token", poster=lambda text: None)
            flow.decide(tmp, roles(), "reject", notified["token"], poster=lambda text: None)
            with self.assertRaises(RuntimeError):
                flow.mark_fixed(tmp, roles(), "designer.demo", ["UI-001-01"])
            done = flow.mark_fixed(tmp, roles(), "frontend.demo", ["UI-001-01"])
            self.assertEqual(done["state"], "awaiting_recheck")
            again = flow.notify_designer(tmp, roles(), "https://example.com/report", poster=lambda text: None)
            self.assertEqual(again["round"], 2)

    def test_pass_archives_without_fix_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_report(Path(tmp))
            notified = flow.notify_designer(tmp, roles(), "https://example.com/report", poster=lambda text: None)
            result = flow.decide(tmp, roles(), "pass", notified["token"], poster=lambda text: None)
            self.assertEqual(result["state"], "passed_archived")
            self.assertIn("已归档", result["message"])
            self.assertFalse((Path(tmp) / "fix-order.json").exists())

    def test_max_rounds_stop(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_report(Path(tmp))
            limited = roles(max_rounds=1)
            notified = flow.notify_designer(tmp, limited, "https://example.com/report", poster=lambda text: None)
            flow.decide(tmp, limited, "reject", notified["token"], poster=lambda text: None)
            flow.mark_fixed(tmp, limited, "frontend.demo", ["UI-001-01"])
            with self.assertRaises(RuntimeError):
                flow.notify_designer(tmp, limited, "https://example.com/report", poster=lambda text: None)
            self.assertEqual(flow.load_flow(tmp)["state"], "stopped_max_rounds")


if __name__ == "__main__":
    unittest.main()
