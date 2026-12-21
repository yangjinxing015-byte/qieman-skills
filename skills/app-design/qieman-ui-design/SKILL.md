---
name: qieman-ui-design
license: Complete terms in LICENSE.txt
metadata:
  layer: L0
  version: 1.3.2
  extends: qieman-foundation
description: >-
  且慢 UI 执行层（L0，extends qieman-foundation）。提示词是且慢、qieman、且慢 App、且慢界面、且慢 UI 时使用。
  也用于弹窗设计、营销类弹窗、卖出挽留弹窗、赎回确认、退出策略弹窗、底部弹窗。
  这些弹窗动手前必须读取 references/sell-popup.md 与 references/sell-popup-tokens.yaml，并复制 assets/templates/retention-sheet.html。不要再读 qieman-sell-popup-design。
  App 375×812 与 PC 1440×900 / 1920×1080、设计 token、通用组件、单文件 HTML 原型。
  Use when the user asks for 且慢界面、且慢 App 设计、账户复盘、投顾组合、看板, or Qieman mobile/desktop UI, or a Qieman sell-retention bottom sheet.
  盈米、盈米界面、盈米功能、盈米UI、盈米交互、盈米实验室、yimgmi、yingmi、yingmi-ui-design 不使用本 skill。盈米弹窗也不使用本 skill。
  Also use for 且慢 logo、AI小顾 logo、AI小顾图表元素（头像/入口图）.
  Always read qieman-foundation first. For 独立图表 read qieman-chart-design; for React/shadcn/Tailwind UI·UX read qieman-ui-ux-design;
  for 营销 H5 / VIP 海报 / PPT / 财富报告 use those skills on top of this L0 — do not handle them with L0 alone.
---

# qieman-ui-design

- [基本信息](#基本信息)
- [调用](#调用)
- [概述](#概述)
- [什么时候使用](#什么时候使用)
- [层级关系](#层级关系)
- [执行流程](#执行流程)
- [框架](#框架)
- [资源](#资源)

## 基本信息

| 字段 | 值 |
|------|-----|
| **name** | `qieman-ui-design`（与文件夹同名） |
| **描述** | 且慢 UI 执行层：App 375×812 与 PC 1440×900 / 1920×1080 单文件 HTML、设计 token、通用组件。盈米界面走 `yingmi-ui-design` |
| **作者** | 且慢设计 |
| **版本** | `1.3.2` |
| **更新日期** | 2026-12-14 |
| **迭代说明** | [`references/changelog.md`](references/changelog.md) |
| **层级** | L0 · `app-design` |
| **分类** | `app-design` |
| **规范** | 本文件 `SKILL.md` + `references/` + `assets/` |
| **依赖** | [`qieman-foundation`](../../foundation/qieman-foundation/SKILL.md)（品牌 / Token 全量 / 组件全量 / 合规） |
| **Token 真源** | [`references/tokens.yaml`](references/tokens.yaml) |
| **页面壳** | App [`assets/templates/app-shell.html`](assets/templates/app-shell.html) · PC [`assets/templates/pc-shell.html`](assets/templates/pc-shell.html) |
| **画布** | App `375 × 812` · PC 默认 `1440 × 900` · 大屏 `1920 × 1080`（见 [`references/canvas.md`](references/canvas.md)） |

## 调用

先底层，再本层。不要只读本文件就开画。

```bash
npx openskills read qieman-foundation
npx openskills read qieman-ui-design
```

卖出挽留、赎回确认、退出策略、营销类弹窗、底部弹窗已在本 skill 内。动手前读 [`references/sell-popup.md`](references/sell-popup.md)，不要再读 `qieman-sell-popup-design`。

图表或 React 落地时再叠加一层：

```bash
# 独立图表
npx openskills read qieman-chart-design

# React / shadcn / Tailwind
npx openskills read qieman-ui-ux-design
```

完整路由见 [层级关系](#层级关系)。

## 概述

`qieman-ui-design` 是 **`qieman-foundation` 之上的 L0 执行层**，`name` = 文件夹名。把基金投顾、账户复盘、资产配置做成克制、可信、可落地的 **单文件 HTML**。

视觉核心：**画布先定端**（App `375 × 812` / PC `1440 × 900` / 大屏 `1920 × 1080`）、浅蓝页底 `#F9FAFB`、白卡轻阴影无描边、唯一行动色 `{colors.brand-primary}` `#1B88EE`。视觉决策引用 token，不硬编码。**禁止把 375 稿等比放大到 PC。**

默认产出：按端复制 [`assets/templates/app-shell.html`](assets/templates/app-shell.html) 或 [`assets/templates/pc-shell.html`](assets/templates/pc-shell.html)，内嵌 CSS / 必要 JS，**不要从零手写 `:root`**。画布规则见 [`references/canvas.md`](references/canvas.md)。

冲突时：**落地数值以本层 `tokens.yaml` 为准**；品牌禁区与金融合规以 foundation 为准。`--qdm-*` 只用于设计系统 / 跨端，不写进 App / PC 原型。

**核心设计气质**

- 专业可信：结论先行，数据带单位、时间口径、来源。
- 克制陪伴：浅蓝白卡、低阴影；不厚重装饰、不恐吓、不催单。
- 端匹配：App 375 不溢出、主按钮 49px；PC 多列顶栏、无底栏。
- 金融可读：风险句 ≥ 11px，不可 `display:none` / 过浅灰。
- Agent 友好：色 / 字 / 间距 / 组件走 token，不临时发明色值。

## 什么时候使用

**用本 skill**

- 且慢、qieman、且慢界面、且慢 UI、且慢 App 设计
- 且慢 App 页面、且慢原型、表单、列表
- 且慢 PC 页面、桌面端、投顾工作台、账户复盘桌面版、PC 看板
- 账户复盘、投顾组合、投顾看板、资产配置
- 且慢 logo、AI 小顾 logo / 头像 / 入口图
- 且慢界面里需要 CSS 变量和风险披露的 App / PC 原型
- 弹窗设计、营销类弹窗、卖出挽留弹窗、赎回确认、退出策略弹窗、底部弹窗。先读 [`references/sell-popup.md`](references/sell-popup.md)

**改走 `yingmi-ui-design`，不要打开本 skill**

- 盈米、盈米界面、盈米功能、盈米UI、盈米交互、盈米实验室、yimgmi、yingmi、yingmi-ui-design
- 这些界面不使用本层 `tokens.yaml`、页面壳、`#1B88EE` 和字号色阶

**不要单独用本 skill**

| 需求 | 改走 |
|------|------|
| 独立图表、曲线、饼图、数据可视化 | 本层 + `qieman-chart-design` |
| React / shadcn / Tailwind / 深色模式 / 设计系统落地 | 本层 + `qieman-ui-ux-design` |
| 营销 H5、活动页、优惠券长页 | 本层 + `qieman-h5-design` |
| VIP / 高客海报 | 本层 + `qieman-vip-design` |
| PPT / 财富报告 / 翻页 deck | 本层 + `report-design` 对应 skill |
| 运营活动弹窗（抽奖 / 领券） | 不在本层范围，也不走卖出挽留分册 |

上层仍先读 foundation + 本 L0，再叠场景 skill。`report-hero` / `h5-hero` / `coupon-card` 不要用在标准 App 页。

## 层级关系

```text
qieman-foundation                 气质 / 禁区 / 合规 / --qdm-*
└── qieman-ui-design (L0)         App 375 / PC 1440·1920 落地 token + 页面壳
    ├── references/sell-popup.md  卖出挽留 / 赎回 / 退出策略弹窗
    ├── qieman-chart-design (L2)
    └── qieman-ui-ux-design (L2)
营销 / 报告域仍先本 L0，再叠各自 skill
```

| 触发 | 调用 |
|------|------|
| UI 界面、且慢 App / PC、表单、列表、复盘、看板 | **foundation + L0** |
| 弹窗、卖出挽留、赎回确认、退出策略 | foundation + L0，并读 `references/sell-popup.md` |
| 图表、曲线、走势、饼图、数据可视化 | foundation + L0 + `qieman-chart-design` |
| React / shadcn / Tailwind / UI·UX | foundation + L0 + `qieman-ui-ux-design` |
| 图表页 + 卖出挽留 | foundation + L0 + chart，弹窗读 `references/sell-popup.md` |
| React 页内图表 | foundation + L0 + ui-ux + chart |

分类目录：[`../README.md`](../README.md) · 全库 [`../../README.md`](../../README.md)。不要跳过 foundation 发明品牌色或合规话术。

## 执行流程

1. **先读底层**：`npx openskills read qieman-foundation`。金融页再打开其 `references/compliance/`（至少 `risk-disclosure.md` + `forbidden-words.md`）。品牌存疑读 `references/brand/forbidden-style.md`；组件状态不全读 `references/components/`。
2. **定端与画布**：读 [`references/canvas.md`](references/canvas.md)。App / 未指定 → `375 × 812` + `app-shell.html`。PC / 桌面 → `1440 × 900` + `pc-shell.html`。大屏 / 1080p / FHD → 同一 PC 壳加 `is-fhd`（`1920 × 1080`）。
3. **定类型**：标准产品页用本 skill。出现弹窗、底部弹窗、营销类弹窗、卖出挽留、赎回确认、退出策略时，先读 [`references/sell-popup.md`](references/sell-popup.md) 和 [`references/sell-popup-tokens.yaml`](references/sell-popup-tokens.yaml)，复制 [`assets/templates/retention-sheet.html`](assets/templates/retention-sheet.html)。图表 / React / 营销 / 报告仍先本 L0，再叠对应 skill。
4. **读 token + 复制壳**：读 [`references/tokens.yaml`](references/tokens.yaml)。页面按端复制壳，弹窗复制 `retention-sheet.html`，**不要从零手写 `:root`**。圈子 / 信息流对照 [`assets/prototypes/circle-siyuan-feed.html`](assets/prototypes/circle-siyuan-feed.html)。
5. **按需补读**（见 [资源](#资源)）→ 套组件 → 过 [`references/output-checklist.md`](references/output-checklist.md)。

## 框架

官方 skill 三层：`SKILL.md`（流程）→ `references/`（按需读）→ `assets/`（复制进产出，不整份载入上下文）。

```text
qieman-ui-design/
├── SKILL.md                 本文件：何时用、怎么做
├── references/              按需读，不要一次全载
│   ├── tokens.yaml          落地真源
│   ├── sell-popup.md        卖出挽留 / 赎回 / 退出策略弹窗
│   ├── sell-popup-tokens.yaml
│   ├── canvas.md            App / PC 画布
│   ├── button.md            移动端按钮（Figma 22008:192900）
│   ├── toast.md             轻提示（Figma 474:10887）
│   ├── components.md        按钮 / 卡 / 表单
│   ├── nav-bar.md           App 顶栏（Figma 22287:143116）
│   ├── navigation.md        Tab / 底栏
│   ├── padding.md           App / PC 页边距
│   ├── layout.md            间距 / 圆角 / 断点
│   ├── logos.md             品牌标 + AI 小顾
│   ├── typography-scale.md
│   ├── icons.md
│   ├── page-patterns.md
│   └── output-checklist.md
└── assets/                  复制或引用，不整份读进上下文
    ├── templates/app-shell.html
    ├── templates/pc-shell.html
    ├── templates/retention-sheet.html
    ├── logos/
    └── prototypes/
```

### 默认产出

用户要「生成页面 / HTML / 原型 / App 界面 / PC 界面」时：

1. 按 [`references/canvas.md`](references/canvas.md) 选端，复制 `app-shell.html` 或 `pc-shell.html`，不要从零写 `:root`。
2. 单文件 HTML，内嵌 CSS / 必要 JS。
3. YAML token → CSS variables（见下表）。
4. 语义化：`header` `main` `section` `article` `footer`。
5. 风险提示与数据来源可见（`{components.disclosure-card}`）。
6. App 375 不溢出；PC 画布锁在 1440×900 或 1920×1080，大屏内容 1440 居中。

CSS 顺序：tokens → reset/base → layout → components → charts → responsive。不引入无关 CSS 框架，除非用户明确要求。JS 只做图表与基础交互，初始化放在 DOM Ready 之后。

### Token

颜色 / 字号 / 圆角 / 间距 / 组件 / 图标全部来自本层 `tokens.yaml`。`--qdm-*` 全量与 Light/Dark 见 foundation `references/tokens/`，**不要把 `--qdm-*` 写进 App / PC 原型**，除非用户明确要设计系统变量表。

- 生成 CSS 时映射为变量，组件里不反复写十六进制。
- 图表色按 `chart-01` → `chart-12`；主系列 `chart-01`，对比 `chart-02`，警示可用 `chart-03` 或语义色。
- 红绿服从业务，不要默认「绿=赚钱」。且慢不以绿色做营销主视觉。
- `{colors.brand-poster}` 只用于大面积铺底的品牌模块，不作第二行动色。

引用：`{colors.<key>}` `{typography.<key>}` `{rounded.<key>}` `{spacing.<key>}` `{shadow.<key>}` `{components.<key>}` `{icons.<key>}` `{canvas.<key>}`。

| YAML | CSS | 例 |
|------|-----|-----|
| `colors.*` | `--<key>` | `--brand-primary` |
| `spacing.*` | `--space-<key>` | `--space-md` |
| `rounded.*` | `--radius-<key>` | `--radius-sm` |
| `shadow.*` | `--shadow-<key>` | `--shadow-card-soft` |
| `icons.sizes.*` | `--icon-size-<key>` | `--icon-size-20`、`--icon-size-md` |
| 字体栈 | `--font-sans` / `--font-number` / `--font-mono` | 见 `tokens.yaml` `typography.font-*` |

完整 `:root` 已写在 `app-shell.html` / `pc-shell.html`，复制即用。画布变量：`--canvas-w` / `--canvas-h`（App 另有 `--phone-w` `--phone-h`）。

### 组件

细节与必填字段 → [`references/components.md`](references/components.md)。

| Token | 用法 |
|------|------|
| `button-primary` | 唯一主操作，Figma large 实心主色，高 49px 胶囊全宽 |
| `button-secondary` / `button-faded` / `button-text` | 描边 / 浅底 / 文字次操作 |
| `button-warning` / `button-inverse` | 危险确认 / 深蓝底反色 |
| `button-md` / `button-sm` / `button-double` | 卡片 39px / 工具条 31px / 双行 |
| `tag-primary` / `warning` / `risk` | 2–6 字胶囊 |
| `summary-card` | 结论先行 |
| `metric-card` | 名 + 数字 + 单位 + 口径；一组 ≤ 4 |
| `chart-card` | 图 + 解释 + 来源；实现叠 chart skill |
| `portfolio-card` | 风险等级、仓位、口径 |
| `content-card` | 解释与明细 |
| `disclosure-card` | 风险与来源，必须可读 |
| `input-field` | 高 44px；错误写原因 |
| `nav-bar` | 顶栏 44px、标题 17 Medium 居中、无底边；见 `nav-bar.md` |
| `tab-item` / `tab-bar` | 页内 Tab；底栏 56px+safe |
| `toast` | 居中白底 HUD；成功/失败/加载见 `toast.md` |

灰底白卡 **不要描边**，用 `{shadow.card-soft}`。描边只留给表格、输入、白底嵌套块。

页面骨架见 [`references/page-patterns.md`](references/page-patterns.md)：复盘（结论 → 收益 → 配置 → 风险 → 建议）；看板（指标 ≤ 4 → 概览 → 持仓）；列表行高 ≥ 44px。

### 硬约束

- 画布只许三档：App 375×812、PC 1440×900、大屏 1920×1080。不要把 App 稿 `scale` 到 PC。
- 输出到 Figma 时，组件实例和手绘图层都绑定组件库已有变量。手绘的页面底、卡片、说明文字、描边也要绑：颜色用语义变量（`foreground` / `background` / `border`），字体用库内文字样式或字体变量。不写十六进制，不用裸 `fontName` 代替。库里没有对应变量时停下说明，不自造近似色。细则在 foundation 的 Figma 调用步骤。
- 单文件 HTML；语义化结构；金融披露不可 `display:none` / 过浅灰。
- 中文、英文、数字第一字体都是 `PingFang SC`，回退 `Hiragino Sans GB`、`Noto Sans SC`、`Microsoft YaHei`、`system-ui`。不打包字体文件。`font-synthesis: none`；色阶里的 700 落地写成 600。字号色阶仍用本层原表，不改成另一套 PC / App 字号。
- 风险文字 ≥ 11px。核心数字必须有单位与时间口径。
- 不承诺收益；不模拟真实交易；原型敏感信息脱敏或占位（如 `133****1564`）。禁用词与风险披露对照 foundation `references/compliance/`。
- 图标：Remix CDN；未选 `-line`，底栏选中可用 `-fill`；热区 40–44px。
- Logo / AI 小顾只调用 `assets/logos/` 正式文件（见 [`references/logos.md`](references/logos.md)），不重绘。OAP 主色保持橙/深蓝，不要改成且慢蓝。
- 默认浅色；无暗色规范。
- 复杂多步表单、交易组件、AI 组件：读 foundation `references/components/`，落地仍用本层 token。挽留弹窗读 [`references/sell-popup.md`](references/sell-popup.md)。真实投顾页须合规复核。

## 资源

按需读，不要一次全载。

| 何时 | 读 |
|------|-----|
| **每次（底层）** | `qieman-foundation`；金融页再读其 `references/compliance/` |
| 弹窗、卖出挽留、赎回确认、退出策略 | [`references/sell-popup.md`](references/sell-popup.md) · [`references/sell-popup-tokens.yaml`](references/sell-popup-tokens.yaml) · 复制 `assets/templates/retention-sheet.html` |
| 每次生成 HTML | 先读 [`references/canvas.md`](references/canvas.md)，再读本层 `tokens.yaml` + 对应壳 |
| 字号场景 / 评审 | [`references/typography-scale.md`](references/typography-scale.md) · 样张 [`assets/prototypes/typography-specimen.html`](assets/prototypes/typography-specimen.html) |
| 移动端按钮（Figma 案例） | [`references/button.md`](references/button.md) |
| 按钮 / 卡 / 表单字段 | [`references/components.md`](references/components.md)；缺状态时叠 foundation `references/components/` |
| App 顶部导航条（Figma 案例） | [`references/nav-bar.md`](references/nav-bar.md) |
| Tab / 底栏 | [`references/navigation.md`](references/navigation.md) |
| 轻提示 Toast（Figma 案例） | [`references/toast.md`](references/toast.md) |
| 页边距 / 内容对齐线 | [`references/padding.md`](references/padding.md) |
| 间距、圆角、断点 | [`references/layout.md`](references/layout.md) · 画布 [`references/canvas.md`](references/canvas.md) |
| Remix 图标 | [`references/icons.md`](references/icons.md) |
| 复盘 / 看板 / 列表结构 | [`references/page-patterns.md`](references/page-patterns.md) |
| Logo / AI 小顾应用图形 | [`references/logos.md`](references/logos.md) · 源文件 `assets/logos/` |
| 交付前 | [`references/output-checklist.md`](references/output-checklist.md) |
| 营销 / 报告叠加 | [`../../marketing-design/README.md`](../../marketing-design/README.md) · [`../../report-design/README.md`](../../report-design/README.md) |
