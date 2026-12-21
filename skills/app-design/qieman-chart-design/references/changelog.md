# 迭代说明

新记录写在旧条目上面。已有条目保留，不改写。

## 2026-12-15 · 1.1.1 图表字体回退

相对商店已发布 1.1.0，图表字体重回退从 MiSans 改为 Microsoft YaHei，与 L0 字体栈一致。组件种类和色板没有改。

## 2026-09-15 · 1.1.0 可调用图表组件

对比商店历史包 `qieman-chart-design` v1.0.0（描述仍是「图表与数据可视化」，调用 Chart.js / Plotly / D3 / matplotlib）与本次 2026-09-15 改版。

历史描述原文：

> 且慢 App 图表与数据可视化（L2，extends qieman-ui-design）。当用户提及图表设计、曲线、走势图、饼图、柱状图、折线图、数据可视化时，在 qieman-ui-design 之上叠加本 skill。

## 定位变了什么

| | 历史 v1.0.0 | 本次 |
|--|-------------|------|
| 职责 | 通用数据可视化指南 | 且慢 App **可调用图表 UI 组件** |
| 设计稿 | 无 Figma 映射 | [Qieman Design Charts](https://www.figma.com/design/e0e7HneAYwkFrP0efHp2gj/%F0%9F%8C%9F-Qieman-Design-Charts) |
| 生成方式 | 按指南手写 Chart.js / Plotly / D3 / matplotlib | 唯一入口 `QiemanChart.render(el, spec)` |
| 依赖 | 只叠 L0 | foundation + L0 + 本 L2 |
| 色板 | 散落在 `color-palettes.md` | 本层 `tokens.yaml` + `chart-band-*`，对照 Figma 29238:3379 |

## 组件

历史：文字建议选柱 / 折 / 饼 / 散点 / 热力 / 面积 / 箱线 / 直方图，无实现。

本次按稿落地，禁止再起一套 Chart.js 皮肤：

| `type` | 说明 |
|--------|------|
| `bidirectional` | 负向 / 正向 / 温度带+折线 |
| `column` | 带轴纵向柱 |
| `bar` | 横向占比 |
| `line` / `area` | 走势、区域折线 |
| `scale` | 规模变动 |
| `pie` / `donut` / `sunburst` | 饼、环、旭日 |
| `flow` / `sankey` | 资金流、资产负债 / 年收支 |
| `progress` / `share` | 滑条、舒适区间、四笔钱 |
| `treemap` | 矩形树图 |
| `gauge` | 仅 `percent` / `score`（已删左右对半盘） |
| `radar` | 网状图 |
| `correlation` | 相关性热力 |

## 文件

**新增：** `assets/qieman-charts.js` · `assets/qieman-charts.css` · `references/tokens.yaml` · `references/components.md` · `html/chart-gallery.html` · `assets/templates/chart-card.html` · `examples/market-dashboard.html` · `examples/market-dashboard-pc.html`

**保留但降级：** Chart.js / Plotly / D3 / matplotlib 指南与旧 HTML 模板，仅非 App 输出后备；`color-preview.html` 改到 `html/`。

## Agent 行为

- 选 `type` 后调用 `QiemanChart.render`，不要手写新图。
- 金融图必须有来源 + 风险句；涨跌色跟业务。
- 对照 `html/chart-gallery.html` 验收间距、色带、图例。
