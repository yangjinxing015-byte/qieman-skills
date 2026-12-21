#!/usr/bin/env python3
"""Fill templates/ui-acceptance-report.html. Do not hand-write HTML reports."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

from report_model import build_payload, load_raw_from_dir
from reporting import render_payload


def main(argv=None):
    parser = argparse.ArgumentParser(description='按 V1.1 官方模板渲染 UI 走查报告')
    parser.add_argument('--data-dir', help='含 report-data.json 或 pages.json + issues.json 的目录')
    parser.add_argument('--data', help='完整 report-data.json 路径')
    parser.add_argument('--out', help='输出目录，默认与数据目录相同')
    parser.add_argument('--template', default='', help='覆盖模板路径，默认 templates/ui-acceptance-report.html')
    parser.add_argument('--task-id', default='', help='任务名，写入报告标题')
    args = parser.parse_args(argv)
    if args.data:
        source = Path(args.data)
        raw = json.loads(source.read_text(encoding='utf-8'))
        out = Path(args.out or source.parent)
    elif args.data_dir:
        source = Path(args.data_dir)
        raw = load_raw_from_dir(source)
        out = Path(args.out or source)
    else:
        raise SystemExit('需要 --data-dir 或 --data')
    payload = build_payload(raw, out, args.task_id or raw.get('task_id') or out.name)
    summary = render_payload(out, payload, args.template or None)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print('[Done] ' + str(out / 'ui-acceptance-report.html'))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as exc:
        print('[FAIL] ' + str(exc), file=sys.stderr)
        sys.exit(1)
