"""Normalize UI walkthrough data into the V1.1 report payload."""
from __future__ import annotations

import csv
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


DIMS = ['尺寸布局', '字体排版', '颜色Token', '组件状态', '交互流程', '暗黑模式', '多端适配', '可访问性']
STATUSES = ['待确认', '待修复', '修复中', '待回归', '已关闭']
WEIGHTS = {'P0': 30, 'P1': 15, 'P2': 5, 'P3': 1}
PRIORITY_ALIASES = {
    '高': 'P1', 'high': 'P1',
    '中': 'P2', 'medium': 'P2',
    '低': 'P3', 'low': 'P3',
}
ISSUE_TYPE_ALIASES = {
    '颜色': '颜色', '颜色体系': '颜色', 'color': '颜色',
    '字体': '字体', '字体与排版': '字体', '排版': '字体',
    '间距': '间距', '间距与边距': '间距', '边距': '间距',
    '圆角': '圆角',
    '布局': '布局', '布局与对齐': '布局',
    '层级': '层级', '元素层级': '层级',
    '图标': '图标', '图标样式': '图标',
}
TEMPLATE_MARKERS = (
    'qieman-ui-acceptance-report-template v1.1',
    'AI UI 验收工作台',
    'id="summary"',
    'id="projectInfo"',
    'id="gates"',
    'id="dist"',
    'id="pages"',
    'id="fix"',
    'id="method"',
    'id="signoff"',
    'id="drawer"',
    '{{REPORT_JSON}}',
)
DIM_HINTS = (
    (5, ('暗黑', 'dark', 'd01', 'd02', 'd03', 'd04', 'd05', 'd06')),
    (6, ('响应', '适配', '溢出', 'r01', 'r02', 'r03', 'r04', 'r05', 'r06', 'responsive')),
    (4, ('交互', 'i01', 'i02', 'i03', 'i04', 'i05', 'i06', 'i07', 'i08', 'i09', 'i10', 'replay')),
    (7, ('可访问', 'a11y', '对比度', '焦点', '热区')),
    (1, ('字体', '字号', '字重', '行高', '排版', 'v06')),
    (2, ('颜色', '色', 'token', 'v03', '背景色', '文字色')),
    (3, ('组件', '状态', '圆角', '分割', '图标', '内容', 'v01', 'v04', 'v05', 'v08', 'v09')),
    (0, ('尺寸', '间距', '边距', '布局', '对齐', '层级', 'v02', 'v07', 'v10', 'visual_diff')),
)


def _s(value, default=''):
    if value is None:
        return default
    return str(value).strip()


def _rel(path, out_dir):
    text = _s(path)
    if not text:
        return ''
    if text.startswith('data:'):
        return text
    src = Path(text)
    if not src.is_absolute():
        return Path(text).as_posix()
    try:
        return Path(os.path.relpath(str(src.resolve()), str(Path(out_dir).resolve()))).as_posix()
    except Exception:
        return src.name


def _status(value):
    raw = _s(value, '待修复')
    mapping = {
        'new': '待修复', 'open': '待修复', 'todo': '待修复', 'known_existing': '待修复',
        'needs_review': '待确认', 'pending': '待确认', 'not_covered': '待确认',
        'fixed': '已关闭', 'closed': '已关闭', 'done': '已关闭',
        'in_progress': '修复中', 'fixing': '修复中',
        'regression': '待回归',
    }
    return raw if raw in STATUSES else mapping.get(raw.lower(), '待修复')


def _priority(value):
    raw = _s(value, 'P3')
    mapped = PRIORITY_ALIASES.get(raw) or PRIORITY_ALIASES.get(raw.lower())
    if mapped:
        return mapped
    raw = raw.upper()
    return raw if raw in WEIGHTS else 'P3'


def _issue_type(item):
    raw = _s(item.get('type') or item.get('category') or item.get('rule'), 'UI 视觉')
    return ISSUE_TYPE_ALIASES.get(raw) or ISSUE_TYPE_ALIASES.get(raw.lower()) or raw


def _dim(item):
    if isinstance(item.get('dim'), int) and 0 <= item['dim'] < len(DIMS):
        return item['dim']
    name = _s(item.get('dimension') or item.get('dim_name'))
    if name in DIMS:
        return DIMS.index(name)
    blob = ' '.join(_s(item.get(k)) for k in ('category', 'type', 'rule', 'title', 'dimension')).lower()
    for idx, hints in DIM_HINTS:
        if any(h in blob for h in hints):
            return idx
    return 0


def _meas(item):
    meas = item.get('meas')
    if isinstance(meas, (list, tuple)) and len(meas) >= 3:
        return [str(meas[0]), str(meas[1]), str(meas[2])]
    name = _s(item.get('metric') or item.get('diff') or '设计值 → 实际值', '设计值 → 实际值')
    return [name, _s(item.get('expected'), '—'), _s(item.get('actual'), '—')]


def _marks(item):
    marks = item.get('marks') or {}
    if isinstance(item.get('mark_actual'), (list, tuple)) and len(item['mark_actual']) == 4:
        marks = {**marks, 'actual': list(item['mark_actual'])}
    actual = marks.get('actual') if isinstance(marks, dict) else None
    if isinstance(actual, (list, tuple)) and len(actual) == 4:
        return {'actual': [float(actual[0]), float(actual[1]), float(actual[2]), float(actual[3])]}
    return {}


def _page_id(page, index):
    return _s(page.get('id') or page.get('page_id'), f'MAP-{index + 1:03d}')


def normalize_page(page, index, out_dir):
    platform = _s(page.get('platform'), 'H5' if page.get('h5') else 'PC Web')
    h5 = bool(page.get('h5')) if 'h5' in page else platform.upper().startswith('H5')
    width = int(page.get('nw') or page.get('width') or (375 if h5 else 1440))
    height = int(page.get('nh') or page.get('height') or (812 if h5 else 900))
    return {
        'id': _page_id(page, index),
        'name': _s(page.get('name') or page.get('frame_name') or page.get('title'), f'页面 {index + 1}'),
        'page': _s(page.get('page') or page.get('module'), _s(page.get('name'), f'页面 {index + 1}')),
        'route': _s(page.get('route') or page.get('frontend_url') or page.get('url'), '—'),
        'platform': 'H5' if h5 else 'PC Web',
        'theme': 'dark' if _s(page.get('theme')).lower() == 'dark' else 'light',
        'scenario': _s(page.get('scenario') or page.get('state_description'), '默认态'),
        'desc': _s(page.get('desc') or page.get('description'), ''),
        'node': _s(page.get('node') or page.get('frame_id') or page.get('figma_node'), '—'),
        'match': int(page.get('match') or 0),
        'h5': h5,
        'nw': width,
        'nh': height,
        'designShot': _rel(page.get('designShot') or page.get('frame_screenshot') or page.get('figma_screenshot'), out_dir),
        'actualShot': _rel(page.get('actualShot') or page.get('frontend_screenshot') or page.get('screenshot'), out_dir),
        'steps': [str(x) for x in (page.get('steps') or []) if str(x).strip()],
    }


def normalize_issue(item, pages, index):
    page_ids = {p['id']: i for i, p in enumerate(pages)}
    names = {p['name']: i for i, p in enumerate(pages)}
    routes = {p['route']: i for i, p in enumerate(pages)}
    pi = item.get('pi')
    if not isinstance(pi, int):
        key = _s(item.get('page_id') or item.get('pageId'))
        pi = page_ids.get(key)
    if not isinstance(pi, int):
        pi = names.get(_s(item.get('page') or item.get('page_name')))
    if not isinstance(pi, int):
        pi = routes.get(_s(item.get('frontend_url') or item.get('route')))
    if not isinstance(pi, int):
        pi = 0 if pages else 0
    status = _status(item.get('status') or item.get('status0'))
    issue_id = _s(item.get('id') or item.get('issue_id'), f'UI-{index + 1:03d}-01')
    title = _s(item.get('title'), '未命名问题')
    loc = _s(item.get('loc') or item.get('component') or item.get('location'), '—')
    shared = bool(item.get('shared')) or ('全局' in title) or ('全局' in loc)
    return {
        'id': issue_id,
        'pi': pi,
        'priority': _priority(item.get('priority')),
        'type': _issue_type(item),
        'title': title,
        'loc': loc,
        'actual': _s(item.get('actual'), '—'),
        'expected': _s(item.get('expected'), '—'),
        'fix': _s(item.get('fix') or item.get('suggestion'), '按设计参数修正'),
        'conf': int(item.get('conf') or item.get('confidence') or 90),
        'status0': status,
        'status': status,
        'dim': _dim(item),
        'tgt': _s(item.get('tgt') or item.get('target'), 'card'),
        'fx': _s(item.get('fx'), 'none'),
        'meas': _meas(item),
        'file': _s(item.get('file') or item.get('frontend_url') or item.get('source'), '—'),
        'del': _s(item.get('del') or item.get('actual'), '—'),
        'add': _s(item.get('add') or item.get('expected'), '—'),
        'step': int(item.get('step') or 0),
        'time': _s(item.get('time') or item.get('found_at'), ''),
        'shared': shared,
        'marks': _marks(item),
        'pin': int(item.get('pin') or 0),
    }


def _looks_url(value):
    text = _s(value)
    return text.startswith(('http://', 'https://'))


def _page_test_url(pages):
    for page in pages:
        route = _s(page.get('route'))
        if not _looks_url(route):
            continue
        parts = urlsplit(route)
        if parts.scheme in ('http', 'https') and parts.netloc and not parts.username:
            return route
    return ''


def _infer_platform(pages, extra):
    raw = _s(extra.get('platform') or extra.get('platforms'))
    if raw:
        return raw
    if any(p.get('h5') or _s(p.get('platform')).upper().startswith(('H5', 'WEB', 'PC')) for p in pages):
        return 'Web'
    return '—'


def _pick(extra, *keys, default=''):
    for key in keys:
        value = extra.get(key)
        if value not in (None, ''):
            return _s(value)
    return default


def _default_meta(task_id, pages):
    h5 = sum(1 for p in pages if p['h5'])
    pc = len(pages) - h5
    today = datetime.now().strftime('%Y-%m-%d')
    run_id = f"RUN-{datetime.now().strftime('%Y%m%d')}-{re.sub(r'[^A-Za-z0-9]+', '', task_id or 'UI')[:12] or 'UI'}"
    return {
        'task_id': task_id or 'ui-acceptance',
        'title': f'且慢 UI 走查验收报告 · {task_id or "未命名"}',
        'run_id': run_id,
        'date': today,
        'project': task_id or '且慢 UI 走查',
        'project_name': task_id or '且慢 UI 走查',
        'product_module': '—',
        'design_url': '—',
        'test_url': _page_test_url(pages) or '—',
        'design_version': 'Figma 原文件',
        'dev_version': '—',
        'platform': _infer_platform(pages, {}),
        'reviewer': '—',
        'env': '—',
        'commit': '—',
        'baseline': 'Figma 原文件',
        'viewports': 'H5 375 / PC 1440' if h5 and pc else ('H5 375' if h5 else 'PC 1440'),
        'time_range': today,
        'duration': '本次对照',
        'engine': 'Figma MCP 参数核对 + 实现截图',
        'chips': [
            f'{len(pages)} 个画面 · PC {pc} / H5 {h5}',
            '8 个检查维度',
            'V01–V10 参数容差 0',
            '设计稿不标注',
        ],
        'method_steps': [
            {'icon': '⇩', 'title': '拉取设计基准', 'desc': 'Figma 原文件参数与 Token', 'stat': f'{len(pages)} 个画面'},
            {'icon': '⇄', 'title': '路由映射校验', 'desc': 'Frame ↔ 已开发页面', 'stat': '同状态才可比'},
            {'icon': '◉', 'title': '截图与交互录制', 'desc': '只重放安全动作', 'stat': '实现稿可标注'},
            {'icon': '≠', 'title': '视觉差异分析', 'desc': '设计参数完全一致才通过', 'stat': '截图像似不放行'},
            {'icon': '⌖', 'title': '根因与分级', 'desc': 'P0–P3 去重', 'stat': '待确认不扣分'},
            {'icon': '▤', 'title': '生成验收报告', 'desc': 'V1.1 模板渲染', 'stat': '禁止手写 HTML'},
        ],
        'logs': [],
    }


def merge_meta(meta, pages, task_id):
    extra = meta if isinstance(meta, dict) else {}
    base = _default_meta(task_id, pages)
    out = {**base, **{k: v for k, v in extra.items() if v not in (None, '')}}
    out['project_name'] = _pick(extra, 'project_name', 'project', default=base['project_name'])
    out['product_module'] = _pick(extra, 'product_module', 'module', default=base['product_module'])
    out['design_url'] = _pick(extra, 'design_url', 'figma_url', 'figma', default=base['design_url'])
    out['test_url'] = _pick(extra, 'test_url', 'frontend_url', 'entry_url', default=base['test_url'])
    if out['test_url'] in ('', '—') and _looks_url(extra.get('env')):
        out['test_url'] = _s(extra.get('env'))
    out['design_version'] = _pick(extra, 'design_version', 'baseline', default=base['design_version'])
    out['dev_version'] = _pick(extra, 'dev_version', 'commit', default=base['dev_version'])
    out['platform'] = _infer_platform(pages, extra)
    out['reviewer'] = _pick(extra, 'reviewer', 'auditor', 'acceptor', default=base['reviewer'])
    out['date'] = _pick(extra, 'date', 'accepted_at', default=base['date'])
    out['project'] = out['project_name']
    out['baseline'] = out['design_version']
    out['commit'] = out['dev_version']
    out['chips'] = [str(x) for x in (extra.get('chips') or base['chips'])]
    out['method_steps'] = extra.get('method_steps') or base['method_steps']
    out['logs'] = extra.get('logs') or []
    return out


def assign_pins(issues):
    buckets = {}
    for issue in issues:
        buckets.setdefault(issue['pi'], []).append(issue)
    for group in buckets.values():
        for idx, issue in enumerate(group, 1):
            issue['pin'] = issue['pin'] or idx
    return issues


def score_counts(issues):
    scored = [i for i in issues if i['status'] not in ('待确认', '已关闭')]
    counts = {level: 0 for level in WEIGHTS}
    counts.update(Counter(i['priority'] for i in scored))
    fidelity = max(0, 100 - sum(WEIGHTS[level] * counts[level] for level in WEIGHTS))
    return scored, counts, fidelity


def verdict_for(pages, issues):
    scored, counts, fidelity = score_counts(issues)
    pending = [i for i in issues if i['status'] == '待确认']
    covered = all(p.get('actualShot') for p in pages) if pages else False
    grade_ok = counts['P0'] == 0 and counts['P1'] == 0 and counts['P2'] == 0
    count_ok = len(scored) <= 4 and all(i['priority'] == 'P3' for i in scored)
    score_ok = fidelity >= 92
    if not pages:
        reason = '不通过：没有可验收画面'
    elif not covered:
        reason = '不通过：必测覆盖未完成，或仍有未覆盖 / 未结案待确认'
    elif not grade_ok:
        reason = '不通过：存在 P0–P2，或有效未修复问题不少于 5 个'
    elif not count_ok:
        reason = '不通过：存在 P0–P2，或有效未修复问题不少于 5 个'
    elif not score_ok:
        reason = '不通过：还原度低于 92'
    else:
        reason = '通过'
    accepted = covered and grade_ok and count_ok and score_ok
    return {
        'scored': scored,
        'counts': counts,
        'fidelity': fidelity,
        'pending': pending,
        'accepted': accepted,
        'verdict': reason,
    }


def build_payload(raw, out_dir, task_id=''):
    data = dict(raw or {})
    pages = [normalize_page(p, i, out_dir) for i, p in enumerate(data.get('pages') or [])]
    issues = assign_pins([normalize_issue(item, pages, i) for i, item in enumerate(data.get('issues') or [])])
    meta = merge_meta(data.get('meta') or {}, pages, _s(data.get('task_id') or (data.get('meta') or {}).get('task_id') or task_id))
    return {
        'meta': meta,
        'dims': data.get('dims') or DIMS,
        'pages': pages,
        'issues': issues,
        'gaps': data.get('gaps') or [],
    }


def payload_from_audit(cfg, mapping, figma, frontend, audit, out_dir):
    frames = {f.get('frame_key'): f for f in (figma or {}).get('frames') or []}
    states = {s.get('state_id'): s for s in (frontend or {}).get('states') or []}
    pages = []
    for idx, row in enumerate(mapping or []):
        frame = frames.get(row.get('frame_key')) or {}
        state = states.get(row.get('state_id')) or {}
        pages.append({
            'id': _s(row.get('frame_id') or frame.get('frame_id'), f'MAP-{idx + 1:03d}'),
            'name': _s(row.get('frame_name') or frame.get('name'), f'画面 {idx + 1}'),
            'page': _s(frame.get('page_name') or row.get('frame_name'), ''),
            'route': _s(row.get('frontend_url') or state.get('url'), '未匹配'),
            'platform': 'H5' if int((cfg.get('acceptance') or {}).get('viewport_profiles', [{'width': 375}])[0].get('width', 375)) <= 430 else 'PC Web',
            'theme': 'light',
            'scenario': _s(row.get('state_description') or state.get('description'), '默认态'),
            'desc': _s(frame.get('name'), ''),
            'node': _s(row.get('frame_id') or frame.get('node_id'), ''),
            'match': int(round(float(row.get('rule_score') or 0) * 100)) if row.get('rule_score') not in (None, '') else 0,
            'nw': int(((cfg.get('acceptance') or {}).get('viewport_profiles') or [{'width': 375}])[0].get('width', 375)),
            'nh': int(((cfg.get('acceptance') or {}).get('viewport_profiles') or [{'height': 812}])[0].get('height', 812)),
            'designShot': frame.get('screenshot_path') or row.get('frame_screenshot'),
            'actualShot': state.get('screenshot_path') or row.get('frontend_screenshot'),
        })
    raw_issues = []
    for item in (audit or {}).get('issues') or []:
        raw_issues.append({
            **item,
            'id': item.get('issue_id') or item.get('id'),
            'page': item.get('frame_id') or item.get('page'),
            'route': item.get('frontend_url'),
            'type': item.get('category'),
            'loc': item.get('state_id') or item.get('category'),
            'fix': item.get('evidence') or '按设计参数修正',
            'file': item.get('frontend_url') or item.get('figma_url'),
        })
    gaps = (audit or {}).get('gaps') or []
    demo = bool(((audit or {}).get('coverage') or {}).get('demo'))
    figma_urls = [x for x in (cfg.get('figma_urls') or []) if _s(x)]
    entry_urls = [x for x in ((cfg.get('frontend') or {}).get('entry_urls') or []) if _s(x)]
    meta = {
        'task_id': cfg.get('task_id'),
        'title': '且慢 UI 自动走查报告 · ' + _s(cfg.get('task_id'), '未命名'),
        'project': _s(cfg.get('project_name') or cfg.get('task_id'), '且慢 UI 走查'),
        'project_name': _s(cfg.get('project_name') or cfg.get('task_id'), '且慢 UI 走查'),
        'product_module': _s(cfg.get('product_module') or cfg.get('module')),
        'design_url': _s(cfg.get('design_url') or (figma_urls[0] if figma_urls else '')),
        'test_url': _s(cfg.get('test_url') or (entry_urls[0] if entry_urls else '')),
        'design_version': _s(cfg.get('design_version')),
        'dev_version': _s(cfg.get('dev_version') or cfg.get('commit')),
        'platform': _s(cfg.get('platform')),
        'reviewer': _s(cfg.get('reviewer')),
        'env': '离线演示' if demo else '真实环境',
        'engine': 'qieman-ui-acceptance-automation',
        'logs': [[datetime.now().strftime('%H:%M:%S'), '按 V1.1 模板渲染走查报告']],
    }
    return build_payload({'meta': meta, 'pages': pages, 'issues': raw_issues, 'gaps': gaps, 'task_id': cfg.get('task_id')}, out_dir, cfg.get('task_id', ''))


def load_raw_from_dir(report_dir):
    root = Path(report_dir)
    if (root / 'report-data.json').is_file():
        return json.loads((root / 'report-data.json').read_text(encoding='utf-8'))
    pages = json.loads((root / 'pages.json').read_text(encoding='utf-8')) if (root / 'pages.json').is_file() else []
    issues = json.loads((root / 'issues.json').read_text(encoding='utf-8')) if (root / 'issues.json').is_file() else []
    meta = json.loads((root / 'report-meta.json').read_text(encoding='utf-8')) if (root / 'report-meta.json').is_file() else {}
    if isinstance(pages, dict):
        pages = pages.get('pages') or []
    if isinstance(issues, dict):
        issues = issues.get('issues') or []
    return {'meta': meta, 'pages': pages, 'issues': issues, 'task_id': meta.get('task_id', root.name)}


def summary_from_payload(payload, generated_at=None):
    pages = payload['pages']
    issues = payload['issues']
    info = verdict_for(pages, issues)
    meta = payload['meta']
    return {
        'task_id': meta.get('task_id'),
        'generated_at': generated_at or datetime.now(timezone.utc).isoformat(),
        'frame_count': len(pages),
        'frontend_state_count': sum(1 for p in pages if p.get('actualShot')),
        'issues_new': len(info['scored']),
        'issues_known': 0,
        'issues_needs_review': len(info['pending']),
        'issue_priority_counts': info['counts'],
        'open_issue_count': len(info['scored']),
        'fidelity_score': info['fidelity'],
        'acceptance': info['verdict'],
        'coverage_gaps': len(payload.get('gaps') or []),
        'demo': meta.get('env') == '离线演示',
        'is_fully_verified': info['accepted'],
        'note': '还原度只扣去重后的有效未修复问题。待确认单独统计。截图像素相似不能代替本评分。',
    }


def write_sidecar(out_dir, payload, summary):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'report-data.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    issues = payload['issues']
    (out / 'issues.json').write_text(json.dumps(issues, ensure_ascii=False, indent=2), encoding='utf-8')
    (out / 'summary-acceptance.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    columns = ['id', 'priority', 'type', 'title', 'actual', 'expected', 'status', 'file', 'loc']
    with (out / 'issues.csv').open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(issues)
    return summary


def encode_report_json(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')


def render_template(template_text, payload):
    if '{{REPORT_JSON}}' not in template_text:
        raise RuntimeError('官方模板缺少 {{REPORT_JSON}}，禁止用手写 HTML 顶替')
    missing = [mark for mark in TEMPLATE_MARKERS if mark not in template_text]
    if missing:
        raise RuntimeError('官方模板结构被改坏，缺少：' + ', '.join(missing))
    title = payload['meta'].get('title') or '且慢 UI 走查验收报告'
    html = template_text.replace('{{REPORT_TITLE}}', title)
    html = html.replace('{{REPORT_JSON}}', encode_report_json(payload))
    if '{{' in html:
        leftover = sorted(set(re.findall(r'\{\{[A-Z0-9_]+\}\}', html)))
        raise RuntimeError('模板仍有未替换占位符：' + ', '.join(leftover))
    for mark in TEMPLATE_MARKERS:
        if mark == '{{REPORT_JSON}}':
            continue
        if mark not in html:
            raise RuntimeError('渲染结果丢失模板结构：' + mark)
    return html
