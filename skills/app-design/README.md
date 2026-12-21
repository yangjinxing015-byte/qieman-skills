# app-design

且慢 **App 界面与组件** skill 分类。文件夹名 = 各目录 `SKILL.md` 的 `name` 字段。

## Skill 清单

| `name` | 层级 | 路径 | 职责 |
|--------|------|------|------|
| `qieman-ui-design` | L0 | `qieman-ui-design/SKILL.md` | App 执行 token / 页面壳；卖出挽留弹窗在 `references/sell-popup.md`；**extends `qieman-foundation`** |
| `qieman-chart-design` | L2 | `qieman-chart-design/SKILL.md` | 双向图 / 柱状 / 横向柱 / 折线 / 区域折线 / 饼图 / 环图 / 旭日 / 资金流 / 桑基 / 树图 / 仪表盘 / 雷达 / 相关性（`QiemanChart.render`） |
| `qieman-ui-ux-design` | L2 | `qieman-ui-ux-design/SKILL.md` | React + shadcn/ui + Tailwind UI/UX；**extends L0** |

## 调用路由（Agent 必读）

收到用户指令或提示词时，按关键词匹配 **先读 `qieman-foundation`，再读 L0，再叠加 L1/L2**：

### 1. 通用 App UI → `qieman-foundation` + `qieman-ui-design`

**触发词（含同义表述）：**

- UI 界面、UI 设计、界面设计
- 且慢 App 设计、且慢 app 设计、且慢 UI
- App 页面、App 原型、金融 App 界面

**调用：**

```bash
npx openskills read qieman-foundation
npx openskills read qieman-ui-design
```

> L0 已 `extends: qieman-foundation`。冲突时：375 HTML 色值/字号/间距以 L0 `tokens.yaml` 为准；品牌禁区与金融合规以 foundation 为准。

### 2. 弹窗 / 挽留 → foundation + `qieman-ui-design`

**触发词（含同义表述）：**

- 弹窗设计、App 弹窗、底部弹窗
- 营销类弹窗、营销弹窗
- 卖出挽留弹窗、卖出挽留、赎回确认、退出策略弹窗

**调用：**

```bash
npx openskills read qieman-foundation
npx openskills read qieman-ui-design
```

读完 `qieman-ui-design` 后，立刻读它的 `references/sell-popup.md` 和 `references/sell-popup-tokens.yaml`，并复制 `assets/templates/retention-sheet.html`。不要再读 `qieman-sell-popup-design`。弹窗几何与交互以 `sell-popup.md` 为准。

### 3. React / Web UI·UX → foundation + L0 + `qieman-ui-ux-design`

**触发词（含同义表述）：**

- UI/UX、且慢 Web、React 界面、shadcn、Tailwind
- 可访问组件、主题自定义、深色模式、响应式布局、设计系统、组件库

**调用：**

```bash
npx openskills read qieman-foundation
npx openskills read qieman-ui-design
npx openskills read qieman-ui-ux-design
```

> 375 单文件 App HTML 仍走规则 1。本条只用于 React / Next / Vite 落地。

### 4. 含图表的 App UI → foundation + L0 + `qieman-chart-design`

**触发词（含同义表述）：**

- 在 **规则 1** 的 UI 类触发词基础上，额外出现：
- 图表设计、数据可视化、数据图表
- 曲线、走势图、折线图、区域折线图、面积图、K 线
- 饼图、环图、柱状图、横向柱、环形图、面积图、旭日图、资金流、桑基图、进度占比、横向占比、四笔钱、树图、仪表盘、网状图、雷达图、相关性
- 持仓分布、收益曲线、净值走势、板块涨跌、能力雷达

**调用：**

```bash
npx openskills read qieman-foundation
npx openskills read qieman-ui-design
npx openskills read qieman-chart-design
```

### 5. 组合场景

| 场景 | 调用 skill |
|------|------------|
| App 页内卖出挽留弹窗 | foundation + L0，并读 `references/sell-popup.md` |
| App 页内图表（无弹窗） | foundation + L0 + `qieman-chart-design` |
| 图表页 + 卖出挽留弹窗 | foundation + L0 + chart，弹窗读 `references/sell-popup.md` |
| React / shadcn Web 页 | foundation + L0 + `qieman-ui-ux-design` |
| React 页内图表 | foundation + L0 + ui-ux + `qieman-chart-design` |

## 分层关系

```
qieman-foundation
└── qieman-ui-design (L0, extends foundation)
    ├── references/sell-popup.md（卖出挽留，在 L0 内）
    ├── qieman-chart-design (L2, extends L0)
    └── qieman-ui-ux-design (L2, extends L0)
```

L0 token / 组件 / 页面壳见 `qieman-ui-design/SKILL.md`。底层品牌 / 合规见 [`../foundation/qieman-foundation/SKILL.md`](../foundation/qieman-foundation/SKILL.md)。全库目录见 [`../README.md`](../README.md)。
