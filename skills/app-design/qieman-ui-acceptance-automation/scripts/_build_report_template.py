#!/usr/bin/env python3
"""Build the official V1.1 HTML template from the visual shell + report engine."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'output/demo/ui-qa-report/AI_UI走查验收报告_V1.1.html'
ENGINE = ROOT / 'templates/report-engine.js'
DEST = ROOT / 'templates/ui-acceptance-report.html'

SHOT_CSS = """
.scr.shot{background:#fff;position:relative}
.scr.shot img{width:100%;height:100%;object-fit:fill;display:block}
.scr.shot .hots{position:absolute;inset:0}
.hot{position:absolute;display:block}
"""

INFO_TABLE_CSS = """
#projectInfo{margin-top:15px}
.info-table{width:100%;border-collapse:collapse}
.info-table thead th{padding:10px 19px;font-size:11px;font-weight:650;color:var(--muted);background:#f7f9fc;text-align:left;letter-spacing:.3px;border-bottom:1px solid var(--line2)}
.info-table tbody th{width:168px;padding:12px 19px;font-size:12px;font-weight:600;color:#5b6a7e;background:#fafbfc;text-align:left;border-bottom:1px solid var(--line2);white-space:nowrap}
.info-table td{padding:12px 19px;font-size:13px;border-bottom:1px solid var(--line2);word-break:break-all}
.info-table tr:last-child th,.info-table tr:last-child td{border-bottom:0}
.info-table a{color:var(--blue);text-decoration:none;font-weight:600}
.info-table a:hover{text-decoration:underline}
"""

PAGE_CARD_OLD = """.pages{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.pg{background:#fff;border:1px solid var(--line);border-radius:13px;overflow:hidden;cursor:pointer;transition:.18s;display:flex;flex-direction:column;text-align:left;padding:0}
.pg:hover{transform:translateY(-3px);box-shadow:0 12px 28px #1d355020;border-color:#b6d1f4}
.pg-thumb{background:linear-gradient(#e9eef6,#e2e9f3);padding:12px 12px 0;height:176px;overflow:hidden;position:relative;display:flex;justify-content:center;align-items:flex-start}
.pg-thumb .vpbox{box-shadow:0 6px 18px #1d35502e;border-radius:6px 6px 0 0}
.pg-thumb.h5 .vpbox{width:96px}.pg-thumb.pc .vpbox{width:100%}
.pg-info{padding:11px 14px 13px;border-top:1px solid var(--line2)}
.pg-info .l1{display:flex;justify-content:space-between;align-items:center;gap:8px}
.pg-info b{font-size:13px}.pg-info small{display:block;color:var(--muted);font-size:10px;margin:1px 0 8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pg-info .sc{font:700 18px var(--num)}
.pg-tags{display:flex;gap:5px;flex-wrap:wrap;min-height:20px;align-items:center}
.pg-tags .ok{color:var(--green);font-size:11px}
.pg.is-closed,.pg.is-passed{border-color:#c9ead9;background:#fcfffd;box-shadow:inset 0 3px 0 #20a477}
.pg.is-passed:hover{border-color:#8ed4b0;box-shadow:inset 0 3px 0 #20a477,0 12px 28px #1d355020}
.pg.is-preview{cursor:default}
.pg.is-preview:hover{transform:none;box-shadow:inset 0 3px 0 #20a477}
.closed-stamp,.pass-stamp{position:absolute;top:10px;left:10px;z-index:4;display:inline-flex;align-items:center;gap:5px;background:#16845f;color:#fff;font-size:11px;font-weight:700;padding:3px 9px 3px 4px;border-radius:20px;box-shadow:0 4px 12px #16845f40}
.pass-stamp i{width:16px;height:16px;border-radius:50%;background:#fff;color:#16845f;display:grid;place-items:center;font-style:normal;font-size:10px;font-weight:800}
.chip.closed,.chip.passed{background:var(--green-soft);color:var(--green)}
.pg-tags .done-count{color:var(--green);font-size:11px;font-weight:650}
.pass-empty{grid-column:1/-1;display:flex;align-items:center;gap:28px;flex-wrap:wrap;padding:6px 2px 10px}
.pass-empty .pg{width:280px;flex:none}
.pass-note{max-width:420px}
.pass-note .k{font-size:11px;font-weight:700;letter-spacing:.12em;color:var(--green)}
.pass-note b{display:block;font-size:18px;margin:4px 0 8px}
.pass-note p{margin:0;color:#5c6b7e;font-size:13px;line-height:1.7}
.mini-bar{height:4px;background:#edf0f5;border-radius:3px;margin-top:9px;overflow:hidden}.mini-bar i{display:block;height:100%}"""

PAGE_CARD_NEW = """.pages{display:grid;grid-template-columns:repeat(auto-fill,minmax(275px,1fr));gap:16px}
.pg{background:#fff;border:0;border-radius:20px;overflow:hidden;cursor:pointer;transition:.18s;display:flex;flex-direction:column;text-align:left;padding:0;box-shadow:0 8px 28px #1d355014;min-height:299px}
.pg:hover{transform:translateY(-3px);box-shadow:0 14px 32px #1d355022}
.pg-thumb{background:#f4f6fa;height:191px;overflow:hidden;position:relative}
.pg-thumb img{width:100%;height:100%;object-fit:cover;object-position:top center;display:block}
.pg-empty{height:100%;display:grid;place-items:center;color:#b4becb;font-size:12px}
.pg-info{padding:12px 16px 16px}
.pg-info .l1{display:flex;justify-content:space-between;align-items:center;gap:10px}
.pg-info b{font-size:14px;font-weight:400;color:#000;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pg-st{flex-shrink:0;min-width:63px;height:28px;padding:0 12px;border-radius:40px;color:#fff;font-size:14px;line-height:28px;text-align:center}
.pg-st.todo{background:var(--fix-todo)}.pg-st.fixed{background:var(--fix-done)}.pg-st.gap{background:#b4becb}
.pg-pris{display:flex;gap:3px;align-items:center;margin-top:8px;min-height:16px}
.pg-pris.is-fixed{opacity:.4}
.pg-pri{display:inline-flex;align-items:center;justify-content:center;min-width:26px;height:15px;padding:0 6px;border-radius:37px;font-size:11px;line-height:15px;background:var(--pri-soft);color:var(--pri-ink)}
.pg-pri.P3,.pg-pri.none{background:var(--pri3-soft);color:var(--pri3-ink)}
.pg-count{margin-top:12px;font-size:12px;color:#000;opacity:.3}
.pg.is-preview{cursor:default}
.pg.is-preview:hover{transform:none;box-shadow:0 8px 28px #1d355014}
.pass-empty{grid-column:1/-1;display:flex;align-items:center;gap:28px;flex-wrap:wrap;padding:6px 2px 10px}
.pass-empty .pg{width:275px;flex:none}
.pass-note{max-width:420px}
.pass-note .k{font-size:11px;font-weight:700;letter-spacing:.12em;color:var(--fix-done)}
.pass-note b{display:block;font-size:18px;margin:4px 0 8px}
.pass-note p{margin:0;color:#5c6b7e;font-size:13px;line-height:1.7}"""


def main():
    html = SRC.read_text(encoding='utf-8')
    engine = ENGINE.read_text(encoding='utf-8').strip()
    if '<script>' not in html:
        raise RuntimeError('V1.1 shell missing script block')
    shell = html.split('<script>', 1)[0]
    shell = shell.replace('<!doctype html>', '<!doctype html>\n<!-- qieman-ui-acceptance-report-template v1.1 -->', 1)
    shell = shell.replace(
        '<title>AI UI 走查验收报告 V1.1｜RUN-20261026-025</title>',
        '<title>{{REPORT_TITLE}}</title>',
        1,
    )
    if SHOT_CSS.strip() not in shell:
        shell = shell.replace('</style>', SHOT_CSS + '</style>', 1)
    if INFO_TABLE_CSS.strip() not in shell:
        shell = shell.replace('</style>', INFO_TABLE_CSS + '</style>', 1)
    if PAGE_CARD_OLD not in shell:
        raise RuntimeError('V1.1 page-card CSS missing, cannot apply Figma card style')
    shell = shell.replace(PAGE_CARD_OLD, PAGE_CARD_NEW, 1)
    shell = shell.replace(
        '--p0:#8f1d2c;--p1:#ce4444;--p2:#e0902a;--p3:#7a8fa8;',
        '--p0:#8f1d2c;--p1:#ce4444;--p2:#e0902a;--p3:#7a8fa8;\n  --fix-todo:#e03030;--fix-done:#07ad8f;--pri-soft:#f7c2c2;--pri-ink:#e11b1b;--pri3-soft:#d8d8d8;--pri3-ink:#694d4d;',
        1,
    )
    replacements = [
        ('<a class="nav" href="#pages" data-sec="pages"><i>▣</i>页面清单<span class="cnt">20</span></a>',
         '<a class="nav" href="#pages" data-sec="pages"><i>▣</i>页面清单<span class="cnt" id="navPageCnt">—</span></a>'),
        ('<div class="sidefoot"><div class="avatar">设</div><div><b>设计验收团队</b><small>RUN-20261026-025</small></div></div>',
         '<div class="sidefoot"><div class="avatar">设</div><div><b>设计验收团队</b><small id="metaRun">—</small></div></div>'),
        ('<div><div class="crumb">AI UI 验收工作台 / 验收任务 / <span class="num">RUN-20261026-025</span> · V1.1</div><h1>且慢 Web 全站 UI 走查验收报告</h1></div>',
         '<div><div class="crumb">AI UI 验收工作台 / 验收任务 / <span class="num" id="metaCrumb">—</span> · V1.1</div><h1 id="metaTopTitle">UI 走查验收报告</h1></div>'),
        ('<div class="eyebrow">AI UI WALKTHROUGH REPORT · 2026-10-26</div>',
         ''),
        ('<h2>且慢 Web 全站 UI 走查验收报告</h2>',
         '<h2 id="metaHeroTitle">UI 走查验收报告</h2>'),
        ('<div class="hero-chips"><span class="hchip">20 个页面 · PC 12 / H5 8</span><span class="hchip">8 个检查维度 · 160 检查点</span><span class="hchip">浅色 + 暗黑双主题</span><span class="hchip">设计基准 Figma v1.8</span></div>',
         ''),
        ('        <div class="card meta-grid rv">\n          <div><small>项目</small><b>且慢 Web 改版 · PRJ-001</b></div>\n          <div><small>目标环境</small><b>test.qieman.local</b></div>\n          <div><small>代码版本</small><b class="num">develop @ a82d9c1</b></div>\n          <div><small>设计基准</small><b>Figma · baseline-v1.8（已锁定）</b></div>\n          <div><small>走查视口</small><b>PC 1440×900 / H5 375×812</b></div>\n          <div><small>执行时间</small><b class="num">2026-10-26 14:12 – 14:31</b></div>\n          <div><small>总耗时</small><b class="num">18m 42s</b></div>\n          <div><small>走查引擎</small><b>AI 视觉差异 + DOM 断言 + 交互录制</b></div>\n        </div>',
         '        <div class="card rv" id="projectInfo">\n          <div class="cardhead"><div><b>一、基础项目信息</b><small>本次走查对应的项目、稿面、环境和验收范围</small></div></div>\n          <table class="info-table" id="metaGrid"></table>\n        </div>'),
        ('<small>7 项规则 · 全部通过才可无条件放行</small>',
         '<small id="gateRuleHint">4 项规则 · 覆盖、等级、数量、还原度全部通过才可放行</small>'),
        ('        <div class="card rv"><div class="body"><div class="pipe">\n          <div class="pstep"><div class="pc">⇩</div><b>拉取设计基准</b><small>Figma baseline-v1.8</small><em>20 Frames · 12s</em></div>\n          <div class="pstep"><div class="pc">⇄</div><b>路由映射校验</b><small>Frame ↔ 实际路由</small><em>17 已确认 · 41s</em></div>\n          <div class="pstep"><div class="pc">◉</div><b>截图与交互录制</b><small>PC / H5 · 浅 / 暗</small><em>80 步骤 · 6m 18s</em></div>\n          <div class="pstep"><div class="pc">≠</div><b>视觉差异分析</b><small>像素 + 语义 Token 对比</small><em>28 处差异 · 4m 02s</em></div>\n          <div class="pstep"><div class="pc">⌖</div><b>根因与源码定位</b><small>DOM → 组件 → 文件</small><em>28 条归因 · 5m 47s</em></div>\n          <div class="pstep"><div class="pc">▤</div><b>生成验收报告</b><small>门禁评估与修复建议</small><em>1m 42s</em></div>\n        </div></div></div>',
         '        <div class="card rv"><div class="body"><div class="pipe" id="methodPipe"></div></div></div>'),
        ('点击卡片进入该页问题详情，可用 ← → 切换本页问题。评分 = 100 − 未关闭问题扣分（P1 −14 / P2 −6 / P3 −2）。该页问题全部关闭后记为已通过。',
         '点击卡片进入该页问题详情，可用 ← → 切换本页问题。整批还原度 = 100 − 30×P0 − 15×P1 − 5×P2 − 1×P3。待确认不扣分。没有实现截图不能记为通过。'),
        ('核心流程不可用 / 严重错误，立即阻断发布。本次未发现。',
         '样式或交互完全偏离并严重影响体验，发布前必须修复。'),
    ]
    for old, new in replacements:
        if old not in shell:
            raise RuntimeError('V1.1 shell changed, cannot bind: ' + old[:80])
        shell = shell.replace(old, new, 1)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(
        shell
        + '<script>\nconst REPORT = {{REPORT_JSON}};\n'
        + engine
        + '\n</script>\n</body>\n</html>\n',
        encoding='utf-8',
    )
    print(DEST)


if __name__ == '__main__':
    main()
