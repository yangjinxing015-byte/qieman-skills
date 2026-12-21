"""Render the official V1.1 UI walkthrough report from template + JSON."""
from __future__ import annotations

from pathlib import Path

from report_model import (
    build_payload,
    load_raw_from_dir,
    payload_from_audit,
    render_template,
    summary_from_payload,
    write_sidecar,
)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TEMPLATE = ROOT / 'templates' / 'ui-acceptance-report.html'


def resolve_template(template_file=None):
    path = Path(template_file) if template_file else DEFAULT_TEMPLATE
    if not path.is_file():
        path = DEFAULT_TEMPLATE
    if not path.is_file():
        raise FileNotFoundError('缺少官方模板 templates/ui-acceptance-report.html')
    return path


def render_payload(out_dir, payload, template_file=None):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    html = render_template(resolve_template(template_file).read_text(encoding='utf-8'), payload)
    (out / 'ui-acceptance-report.html').write_text(html, encoding='utf-8')
    summary = summary_from_payload(payload)
    write_sidecar(out, payload, summary)
    return summary


def write_acceptance(out_dir, cfg, mapping, figma, frontend, audit, template_file):
    payload = payload_from_audit(cfg, mapping, figma, frontend, audit, out_dir)
    return render_payload(out_dir, payload, template_file)


def render_from_dir(report_dir, template_file=None, task_id=''):
    raw = load_raw_from_dir(report_dir)
    payload = build_payload(raw, report_dir, task_id or raw.get('task_id') or Path(report_dir).name)
    return render_payload(report_dir, payload, template_file)
