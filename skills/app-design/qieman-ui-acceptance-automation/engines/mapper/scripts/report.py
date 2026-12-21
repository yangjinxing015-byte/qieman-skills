"""CSV and a self-contained, static visual audit report (images are local files)."""
from __future__ import annotations
import csv
import html
import json
import os
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from common import write_json


CSV_COLUMNS = ['file_key','frame_id','page_name','frame_name','figma_url','state_id','frontend_url',
               'entry_url','state_description','replay_actions','status','rule_score','ai_confidence',
               'score_margin','evidence','frame_screenshot','frontend_screenshot','candidates']


def _rel_image(img, folder):
    if not img or not Path(img).is_file():
        return ''
    return Path(os.path.relpath(img, folder)).as_posix()


def write_outputs(out_dir, figma_data, frontend_data, rows):
    out_dir = Path(out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    write_json(out_dir / 'figma-frames.json', figma_data)
    write_json(out_dir / 'frontend-inventory.json', frontend_data)
    write_json(out_dir / 'figma-url-mapping.json', {'mapping': rows})
    csv_path = out_dir / 'figma-url-mapping.csv'
    with csv_path.open('w', encoding='utf-8-sig', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction='ignore')
        wr.writeheader()
        for row in rows:
            record = {k: (json.dumps(row[k], ensure_ascii=False) if isinstance(row.get(k), (dict, list)) else row.get(k)) for k in CSV_COLUMNS}
            wr.writerow(record)
    tally = Counter(r['status'] for r in rows)
    summary = {'frame_count': figma_data.get('count', 0), 'frontend_state_count': frontend_data.get('count', 0),
               'auto_matched': tally['auto_matched'], 'needs_review': tally['needs_review'],
               'unmatched': tally['unmatched'], 'figma_errors': figma_data.get('errors', []),
               'frontend_error_count': len(frontend_data.get('errors', [])),
               'scan_remaining': frontend_data.get('queue_remaining', 0),
               'note': 'Automatic discovery is bounded, not a proof of complete coverage. Auto matched is not manual verification.'}
    write_json(out_dir / 'summary.json', summary)
    cards = []
    for row in rows:
        frame_path = _rel_image(row.get('frame_screenshot'), out_dir)
        frontend_path = _rel_image(row.get('frontend_screenshot'), out_dir)
        frame_img = f'<img loading="lazy" src="{html.escape(frame_path, quote=True)}" alt="Figma screenshot">' if frame_path else '<div class="empty">未获取 Figma 截图</div>'
        web_img = f'<img loading="lazy" src="{html.escape(frontend_path, quote=True)}" alt="Frontend screenshot">' if frontend_path else '<div class="empty">未获取前端截图</div>'
        tag = row['status']
        def esc(s): return html.escape(str(s if s is not None else ''), quote=True)
        candidates = ', '.join(f"{c['score']}: {c['url']} ({c['state_id']})" for c in row['candidates'])
        cards.append(f'''<article class="card" data-status="{esc(tag)}">
          <div class="card-head"><div><small>{esc(row['page_name'])} · {esc(row['frame_id'])}</small><h3>{esc(row['frame_name'])}</h3></div><span class="status {esc(tag)}">{esc(tag)}</span></div>
          <div class="images"><div><label>Figma Frame</label>{frame_img}</div><div><label>已开发前端页面</label>{web_img}</div></div>
          <div class="meta"><div><b>设计稿</b><a target="_blank" rel="noopener" href="{esc(row['figma_url'])}">打开 Figma ↗</a></div>
          <div><b>前端 URL</b>{f'<a target="_blank" rel="noopener" href="{esc(row["frontend_url"])}">{esc(row["frontend_url"])}</a>' if row['frontend_url'] else '<span>暂无匹配</span>'}</div>
          <div><b>状态</b><span>{esc(row['state_description'])}</span></div>
          <div><b>证据</b><span>{esc(row['evidence'])}</span></div><div><b>规则分 / 差距</b><span>{esc(row['rule_score'])} / {esc(row['score_margin'])}</span></div></div>
          <details><summary>候选记录（Top K）</summary><p>{esc(candidates)}</p></details>
        </article>''')
    page = '''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Figma ↔ 前端自动映射报告</title><style>
    :root{--blue:#1b88ee;--ink:#253346;--line:#e4eaf2}*{box-sizing:border-box}body{margin:0;background:#f5f8fc;color:var(--ink);font-family:Arial,"PingFang SC","Microsoft YaHei",sans-serif}
    header{background:linear-gradient(115deg,#17365c,#2365ac);color:white;padding:35px max(22px,calc((100vw - 1200px)/2))}h1{margin:0 0 9px;font-size:29px}header p{margin:0;color:#d5e7fb}
    main{max-width:1200px;margin:auto;padding:24px}.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:20px}.metric{border-radius:13px;background:#fff;border:1px solid var(--line);padding:18px}.metric strong{display:block;font-size:28px;color:#1e64af}.metric span{font-size:13px;color:#667b90}.toolbar{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 22px}.toolbar button{background:white;border:1px solid #d9e3f1;border-radius:8px;padding:10px 14px;cursor:pointer;color:#456}.toolbar button.active{background:var(--blue);color:#fff;border-color:var(--blue)}
    .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:15px}.card{background:white;border:1px solid var(--line);border-radius:14px;padding:17px;min-width:0;box-shadow:0 4px 18px #a5b8d017}.card-head{display:flex;justify-content:space-between;align-items:center;gap:6px}.card h3{margin:6px 0 15px;font-size:18px}.card small{color:#8494a9}.status{font-size:12px;border-radius:30px;background:#ecf2fa;padding:6px 10px;white-space:nowrap}.status.auto_matched{color:#156ab0;background:#e9f3ff}.status.needs_review{color:#93600b;background:#fff3d9}.status.unmatched{color:#bd4a4a;background:#ffeded}
    .images{display:grid;grid-template-columns:1fr 1fr;gap:10px}.images>div{min-width:0}.images label{display:block;font-size:12px;color:#8b9bb0;padding:4px 0 8px}.images img{display:block;object-fit:contain;object-position:top center;width:100%;height:260px;border-radius:8px;border:1px solid #eaf0f7;background:#f9fbfe}.empty{height:260px;display:flex;align-items:center;justify-content:center;border:1px dashed #cbd7e5;border-radius:8px;font-size:12px;color:#7c8d9d}.meta{margin-top:16px;font-size:12px;line-height:1.6}.meta>div{display:grid;grid-template-columns:75px minmax(0,1fr);padding:7px 0;border-bottom:1px solid #eef2f8}.meta b{color:#71849b;font-weight:500}.meta a{color:#1677c9;overflow-wrap:anywhere}.meta span{overflow-wrap:anywhere}.card details{font-size:12px;color:#667;margin-top:11px}.card details p{overflow-wrap:anywhere}
    @media(max-width:600px){main{padding:14px}.cards{grid-template-columns:1fr}header{padding:25px 18px}}
    </style></head><body><header><h1>Figma × 前端页面自动映射</h1><p>自动探索 · Frame 提取 · 截图对照 · 证据分级（不强制匹配）</p></header>
    <main><section class="metrics">''' + ''.join(f'<div class="metric"><strong>{value}</strong><span>{label}</span></div>' for label, value in [
    ('Figma Frame 数', summary['frame_count']), ('前端状态数', summary['frontend_state_count']), ('自动匹配', summary['auto_matched']), ('待复核', summary['needs_review']), ('未匹配', summary['unmatched'])]) + '''</section>
    <div class="toolbar"><button class="active" data-filter="all">全部</button><button data-filter="auto_matched">自动匹配</button><button data-filter="needs_review">待复核</button><button data-filter="unmatched">未匹配</button></div>
    <section class="cards">''' + ''.join(cards) + '''</section></main><script>
    document.querySelectorAll('[data-filter]').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('[data-filter]').forEach(x=>x.classList.toggle('active',x===b));document.querySelectorAll('.card').forEach(c=>c.hidden=b.dataset.filter!=='all'&&c.dataset.status!==b.dataset.filter)}));
    </script></body></html>'''
    (out_dir / 'report.html').write_text(page, encoding='utf-8')
    return summary
