# 卖出挽留弹窗

本文件是 `qieman-ui-design` 的弹窗规范。提示词出现弹窗、底部弹窗、营销类弹窗、卖出挽留、赎回确认、退出策略时先读本文件，再复制模板。

| 字段 | 值 |
|------|-----|
| **归属** | `qieman-ui-design` 的弹窗分册，不再单独成 skill |
| **规范** | 本文件 + [`sell-popup-tokens.yaml`](sell-popup-tokens.yaml) |
| **依赖** | [`../SKILL.md`](../SKILL.md) 与同目录 [`tokens.yaml`](tokens.yaml) |
| **页面壳** | [`../assets/templates/retention-sheet.html`](../assets/templates/retention-sheet.html) |
| **更新日期** | 2026-12-11 |

## 调用

先读 `qieman-foundation`，再读 `qieman-ui-design`。本文件就是弹窗规范，不要再读 `qieman-sell-popup-design`。

---

## Overview

本分册定义 App 内卖出、赎回、退出策略、暂停计划等关键动作前的 **轻量确认与理性陪伴弹窗**。

视觉核心是：**375 × 812px App 画布、底部全宽弹窗、顶部圆角 24px、高度自适应、24px 居中标题、15px 左对齐正文、11px 左对齐辅助说明**。弹窗要像一次专业投顾提醒，语气克制、可信、温和，不做强营销、不制造焦虑。

本规范 **继承 L0 token**（[`tokens.yaml`](tokens.yaml)），弹窗增量见 [`sell-popup-tokens.yaml`](sell-popup-tokens.yaml)。生成时先复制 [`../assets/templates/retention-sheet.html`](../assets/templates/retention-sheet.html)，不要从零手写 `:root`。

**核心设计气质：**
- 专业可信：用具体影响解释挽留，不恐吓、不承诺收益。
- 克制陪伴：浅渐变、轻卡片、低阴影，不做强营销阻断。
- 选择尊重：主次按钮并存，「仍要卖出」路径必须清晰。
- 移动优先：`375 × 812px` 底部全宽弹窗，高度自适应。
- Agent 友好：视觉决策优先引用 token，不临时硬编码色值。

## When to Use

在已加载 **L0 `qieman-ui-design`** 的前提下，出现以下需求时按本文件绘制：

- **弹窗设计、App 弹窗、底部弹窗**
- **营销类弹窗、营销弹窗**
- **卖出挽留弹窗、卖出挽留、赎回确认、退出策略弹窗**
- 生成基于 `375 × 812px` 的 App 底部弹窗 HTML
- 需要底部全宽弹窗、高度自适应、顶部圆角 24px、无关闭按钮
- 需要根据主题配置蓝 / 黄 / 紫 / 红 / 橙渐变背景

不要用于：

- 普通营销 H5 首屏。
- PC Web 弹窗。
- 纯数据看板。
- 需要复杂交易流程、多步骤表单或全屏确认页的场景。
- 强运营活动弹窗，例如抽奖、领券、积分任务等。

## Token Architecture

### Token 使用规则

- 颜色 / 字号 / 圆角优先来自 **L0** `tokens.yaml`；本层只补充 `canvas`、`backgroundThemes`、`page-mask`、弹窗组件。
- 字号一律 **px**，禁止 pt。可读文字 ≥ 11px。
- 禁止再用 `ink-*`、`brand-primary-hover`、`caution-red` 等旧名（对照 L1 `tokens.yaml` 文件头映射表）。
- 画布与弹窗尺寸来自 `canvas:`；主题渐变来自 `backgroundThemes:`。
- 生成 HTML 时映射为 CSS variables；不要硬编码十六进制。

### Token 引用语法

正文与生成代码中引用 token 时，分区名与 YAML 键名一致。L0 与 L1 增量合并使用：

| YAML 分区 | 引用格式 | 示例 |
|---|---|---|
| `colors` | `{colors.<key>}` | `{colors.brand-primary}` |
| `typography` | `{typography.<key>}` | `{typography.title-lg}` |
| `rounded` | `{rounded.<key>}` | `{rounded.xl}` |
| `spacing` | `{spacing.<key>}` | `{spacing.modal-padding-x}` |
| `shadow` | `{shadow.<key>}` | `{shadow.modal}` |
| `canvas` | `{canvas.<key>}` | `{canvas.appWidth}` |
| `backgroundThemes` | `{backgroundThemes.<key>}` | `{backgroundThemes.blue.gradient}` |
| `components` | `{components.<key>}` | `{components.retention-modal}` |

### YAML → CSS 变量映射

| YAML 分区 | 映射规则 | 示例 |
|---|---|---|
| `colors.*` | `--<key>` | `colors.brand-primary` → `--brand-primary` |
| `spacing.*` | `--space-<key>` | `spacing.md` → `--space-md` |
| `rounded.*` | `--radius-<key>` | `rounded.xl` → `--radius-xl` |
| `shadow.*` | `--shadow-<key>` | `shadow.modal` → `--shadow-modal` |
| 字体族（正文约定） | `--font-sans` / `--font-number` | 见 Technical Implementation |

### 命名原则

- `brand-*` / `text-*`：品牌与文本层级。
- `*-gradient-*`：主题渐变起止色。
- `canvas.*`：App 画布与弹窗几何约束。
- `backgroundThemes.*`：语义化主题渐变包。
- `components.*`：弹窗可复用 UI 模块。

### 在规范分层中的位置（L0 → L1）

| 项目 | 说明 |
|------|------|
| 基础层 | `qieman-ui-design` — 品牌色、字体、按钮气质、风险表达 |
| 本分册 | `references/sell-popup.md` — 弹窗几何、主题渐变、挽留文案结构、双 CTA |
| 冲突处理 | 底部贴边几何 / 无关闭按钮 / 主题渐变 → **以本文件为准**；主色、文本色、字号 px、字体栈 → **以 L0 为准** |

生成任务路径：**读 L0 `tokens.yaml` → 读 `sell-popup-tokens.yaml` → 复制 `../assets/templates/retention-sheet.html` → 改文案与主题**。

### 与 L0 token 的继承关系

必须优先继承 **qieman-ui-design**：

- `{colors.brand-primary}` `#1B88EE`、`{colors.brand-primary-pressed}`、`{colors.text-*}`。
- 字体栈 `--font-sans` / `--font-number`；标题 `{typography.title-lg}`，正文 `{typography.body-sm}`。
- 禁止纯黑、避免低幼、避免过度营销。

弹窗几何（375×812、底部全宽、顶圆角 24px、无关闭按钮）以本层为准。

## Colors

品牌色与文本色 **只用 L0**，不要另起 `ink-*`。

| 角色 | L0 Token | 色值 |
|------|----------|------|
| 主按钮 | `{colors.brand-primary}` | #1B88EE |
| 按下 | `{colors.brand-primary-pressed}` | #0F78D4 |
| 浅底 | `{colors.brand-primary-faded}` | #F0F6FF |
| 标题 / 正文 | `{colors.text-primary}` | #333333 |
| 次按钮 | `{colors.text-secondary}` | #606060 |
| 辅助 / 风险 | `{colors.text-tertiary}` | #999999 |

本层增量：`page-mask`、`card-subtle`、五组 `*-gradient-*`、`theme-orange-accent` / `theme-purple-accent`。

### Modal Background Themes

背景色根据主题随机配置；若用户没有指定主题，可在 5 组中随机选择，但需保证与文案语义相符。所有渐变方向统一为：

```css
linear-gradient(180deg, START 0%, END 100%)
```

| Theme | Start | End | 推荐场景 |
|---|---:|---:|---|
| Blue | `#C7E3FF` | `#F0F6FF` | 稳健陪伴、长期持有、专业建议 |
| Yellow | `#FFF1D4` | `#FEF4FC` | 权益提醒、服务价值、机会说明 |
| Purple | `#DFE1FF` | `#F1F2FB` | 情绪安抚、智能分析、波动陪伴 |
| Red | `#FFEBE1` | `#FEF4FC` | 回撤提醒、亏损确认、风险提示 |
| Orange | `#FFE5D2` | `#FFF6F0` | 费用影响、赎回成本、机会成本 |

### Theme Selection Rules

- 用户因为短期波动想卖出：优先使用 Purple 或 Blue。
- 用户当前亏损或回撤较大：优先使用 Red，但画面要柔和，不要恐吓。
- 用户卖出会产生费用、错过持有权益或影响计划：优先使用 Orange 或 Yellow。
- 用户处于长期策略或投顾组合：优先使用 Blue。
- 不确定语义时，默认使用 Blue。

### Color Don'ts

- 不要使用大面积绿色表达金融收益；且慢金融场景中绿色容易与下跌、亏损产生歧义。
- 不要使用高饱和红色做整屏警告。
- 不要在渐变背景外再叠复杂装饰渐变。
- 不要给白色信息卡加灰色硬描边；通过透明白、间距和底色区分层次。

## Typography

### Font Family

```css
font-family: PingFang SC, Hiragino Sans GB, Noto Sans SC, Microsoft YaHei, system-ui, sans-serif;
font-synthesis: none;
```

正文与数字同一栈，优先 PingFang SC，不要改用 DIN / MiSans 当数字主字体。

### Hierarchy

| Token | Size | Weight | Line Height | Use |
|---|---:|---:|---:|---|
| `{typography.title-lg}` | 24px | 600 | 1.30 | 弹窗标题，**固定居中** |
| `{typography.body-sm}` | 15px | 400 | 1.50 | 主正文、解释说明，**固定左对齐** |
| `{typography.body-strong}` | 15px | 600 | 1.42 | 正文重点词（L1 增量） |
| `{typography.micro-legal}` | 11px | 400 | 1.45 | 辅助说明、风险提示，**固定左对齐** |
| `{typography.helper-strong}` | 11px | 600 | 1.42 | 辅助说明重点（L1 增量） |
| `{typography.button}` | 16px | 600 | 1.0 | 主按钮文字 |
| `{typography.body-sm}` | 15px | 400 | 1.0 | 次按钮文字 |
| `{typography.number-md}` | 22px | 600 | 1.20 | 金额、收益率、持有天数 |

### Typography Principles

- 标题**固定居中排版**，且只表达一个核心结论。
- 标题必须使用 `text-align: center`，禁止左对齐、右对齐。
- 正文必须使用 `text-align: left`，禁止居中或右对齐。
- 辅助说明必须使用 `text-align: left`，禁止居中或右对齐。
- 标题优先 1 行，最多 2 行；超过 2 行必须压缩文案。
- 正文每行不超过 16 个中文字符的阅读密度，避免一大段铺满。
- 辅助说明必须比正文弱，不抢主信息。
- 数字可以略大，但不要做成营销大字报。
- 不要使用 700 或 800 的粗字重；金融场景保持 600 以内更可信。

## Layout

### Canvas

所有设计基于 App 画布：

```css
.app-shell {
  width: 375px;
  min-height: 812px;
  position: relative;
  overflow: hidden;
}
```

### Modal Placement（底部弹窗）

弹窗**固定为底部弹窗**，自屏幕底部滑出，全宽贴底：

```css
.modal-mask {
  position: fixed;
  inset: 0;
  background: rgba(15, 37, 64, 0.42);
  display: flex;
  align-items: flex-end;
  justify-content: center;
}

.retention-modal {
  width: 100%;
  max-height: min(88vh, 680px);
  height: auto;
  overflow: auto;
  border-radius: 24px 24px 0 0;
  padding: 28px 24px calc(20px + env(safe-area-inset-bottom, 0px));
  box-shadow: 0 -8px 32px rgba(27, 78, 140, 0.12);
}
```

解释：

- 弹窗自底部对齐（`align-items: flex-end`），不使用顶部间距或居中悬浮。
- 宽度全宽 `100%`，左右无外边距；内容区内边距左右 `24px`。
- 仅顶部两角圆角 `24px`，底部两角为 `0` 贴边。
- 弹窗高度根据内容自适应。
- 若内容过长，弹窗内部滚动，而不是挤压按钮或溢出屏幕。
- 底部内边距叠加 `safe-area-inset-bottom`，适配 iPhone 底部安全区。

### Modal Internal Structure

推荐结构：

```html
<div class="app-shell">
  <div class="modal-mask">
    <section class="retention-modal theme-blue">
      <div class="hero-visual"></div>
      <h1 class="modal-title">现在卖出，可能错过后续修复</h1>
      <p class="modal-body">市场短期波动较大，建议先看看账户诊断和持有建议，再决定是否卖出。</p>
      <div class="insight-card"></div>
      <div class="actions">
        <button class="primary-button">查看持有建议</button>
        <button class="secondary-button">仍要卖出</button>
      </div>
      <p class="helper-note">投资有风险，历史表现不代表未来。</p>
    </section>
  </div>
</div>
```

### Spacing Rhythm

- 弹窗内边距：顶部 `28px`，左右 `24px`，底部 `20px + safe-area`。
- 视觉插图与标题间距：`16px`。
- 标题与正文间距：`20px`。
- 正文与信息卡间距：`16px`。
- 信息卡与按钮区间距：`20px`。
- 主按钮与次按钮间距：`10px`。
- 辅助说明与按钮区间距：`8px`。

### Modal Height Control

内容高度优先级：

1. 标题和行动按钮必须完整展示。
2. 正文最多 3 行。
3. 信息卡最多 3 条。
4. 辅助说明最多 2 行。
5. 插图高度可从 118px 压缩到 88px。
6. 内容仍超出时，信息卡区域滚动，不压缩按钮。

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Flat | `{shadow.none}` | 页面背景、遮罩下层 |
| Sheet | `{shadow.modal}` | 底部弹窗向上投射阴影 |
| Object | `{shadow.object}` | 插图区、玻璃卡片轻浮起 |

不要使用厚重投影、强玻璃拟态或霓虹光效。层级优先通过渐变背景、透明白卡片、间距和字号建立。

## Shapes

### Radius Scale

| Token | Value | Use |
|---|---:|---|
| `{rounded.none}` | 0px | 弹窗底部贴边 |
| `{rounded.sm}` | 8px | 小标签、图标容器 |
| `{rounded.lg}` | 20px | 信息卡、插图区（L0） |
| `{rounded.xl}` / `{rounded.sheet-top}` | 24px | 弹窗顶部两角 |
| `{rounded.pill}` | 9999px | 主/次按钮 |

弹窗容器仅顶部圆角：`{rounded.xl} {rounded.xl} 0 0`。

## Components

### `{components.modal-mask}`

半透明遮罩层，用于让用户意识到当前处于关键交易确认节点。

- 背景：`rgba(15, 37, 64, 0.42)`。
- 布局：`align-items: flex-end`，弹窗贴底。
- 不使用纯黑遮罩。
- 不要遮罩过重，避免压迫感。

### `{components.retention-modal}`

核心底部弹窗容器。

- 宽度：`100%`（全宽贴底）。
- 圆角：顶部 `24px 24px 0 0`，底部 `0`。
- 背景：主题渐变。
- 阴影：`0 -8px 32px rgba(27, 78, 140, 0.12)`（向上投射）。
- 高度：自适应。
- 最大高度：`min(88vh, 680px)`。
- **禁止元素**：不得出现关闭按钮（×）、顶部拖拽条 / Home 指示条（`sheet-handle`）。

### `{components.hero-visual}`

顶部视觉区，建议使用轻量金融插图、账户卡片、波动曲线、投顾陪伴元素。

- 高度：默认 `118px`。
- 内容多时可压缩到 `88px`。
- 不要出现复杂文字。
- 不要使用低幼 IP。
- 不要堆叠太多金融卡片，最多 2–3 个视觉元素。
- 可以使用透明玻璃卡片、折线图、持有计划图标、日历/目标图标。

### `{components.modal-title}`

弹窗核心观点。

- 必须使用 `{typography.title-lg}`。
- **固定居中排版**：`text-align: center`，禁止左对齐、右对齐。
- 应表达一个明确判断，例如：
  - `现在卖出，可能错过后续修复`
  - `市场波动时，更适合先看诊断`
  - `卖出前，先确认这 2 个影响`
  - `这笔卖出可能影响你的目标计划`

样式：

```css
.modal-title {
  margin: 0 0 20px;
  color: var(--text-primary);
  font-size: 24px;
  font-weight: 600;
  line-height: 1.22;
  text-align: center;
}
```

### `{components.modal-body}`

解释标题背后的原因。

- 使用 `{typography.body-sm}`。
- **固定左对齐**：`text-align: left`，禁止居中或右对齐。
- 建议 1–3 行。
- 避免空泛劝说，必须有具体原因：市场波动、持有期限、费用影响、资产配置偏离、目标计划影响。

样式：

```css
.modal-body {
  margin: 0;
  color: #333333;
  font-size: 15px;
  line-height: 1.48;
  text-align: left;
}
```

### `{components.insight-card}`

承载挽留证据或替代方案。

适合内容：

- 当前策略仍在目标区间内。
- 持有时间较短，短期波动不代表长期结果。
- 卖出可能产生费用或影响计划连续性。
- 可先选择调仓、降低金额、暂停定投、查看投顾建议。

样式：

```css
.insight-card {
  background: rgba(255,255,255,.72);
  border: none;
  border-radius: 20px;
  padding: 16px;
}
```

### `{components.evidence-row}`

信息卡内的条目行。

- 每行由图标、标题、说明组成。
- 最多 3 行。
- 不使用灰色描边分割线。
- 可用 `gap`、淡底色块或微弱蓝色透明线区分。

推荐文案结构：

```text
市场波动：近 1 个月波动放大，短期卖出可能放大损失
持有计划：当前配置仍匹配你的稳健目标
替代方案：可先查看调仓建议，再决定是否卖出
```

### `{components.metric-card}`

用于显示一个关键数据。

- 适合展示：持有天数、累计收益、卖出费用、目标完成度、回撤区间。
- 数字使用 `{typography.number-md}`。
- 卡片无描边。
- 不要超过 2 个并排指标。

### `{components.primary-button}`

主行动按钮，用于承接理性挽留路径。

推荐按钮文案：

- `查看持有建议`
- `先看账户诊断`
- `看看调仓方案`
- `继续持有并提醒我`
- `联系顾问确认`

样式：

```css
.primary-button {
  height: 48px;
  border-radius: 999px;
  background: #1B88EE;
  color: #FFFFFF;
  font-size: 16px;
  font-weight: 600;
  border: none;
}
```

### `{components.secondary-button}`

次行动按钮，用于保留用户原始意图。

推荐按钮文案：

- `仍要卖出`
- `继续卖出`
- `确认卖出`
- `暂不查看，继续操作`

规则：

- 必须清晰可见。
- 不得隐藏在角落。
- 不得使用极低对比度。
- 不得写成含糊文案，例如「不了」或「跳过」。
- 不得比主按钮更强，但必须可点击、可理解。

### `{components.helper-note}`

辅助说明和风险提示。

- 使用 `11px`。
- **固定左对齐**：`text-align: left`，禁止居中或右对齐。
- 文案要短，最多 2 行。
- 适合放：历史业绩不代表未来、基金有风险、投顾建议仅供参考等。

样式：

```css
.helper-note {
  margin: 8px 0 0;
  color: #999999;
  font-size: 11px;
  line-height: 1.45;
  text-align: left;
}
```

## Page Patterns

### 信息优先级与文案策略

卖出挽留弹窗的内容排序应遵循：

1. 用户为什么要停一下。
2. 卖出可能带来的影响。
3. 有什么更稳妥的替代方案。
4. 用户仍然可以继续卖出。

### 推荐文案公式

```text
标题：现在卖出，可能【具体影响】
正文：结合你的【账户 / 策略 / 持有时间 / 市场环境】，建议先【查看建议 / 确认影响】。
证据：最多 2–3 条影响或建议。
主按钮：查看建议 / 看看方案
次按钮：仍要卖出
```

### 场景文案示例

#### 短期波动卖出

```text
标题：市场波动时，先别急着卖出
正文：近阶段市场波动放大，短期卖出可能把浮动亏损变成实际亏损。建议先看看账户诊断，再做决定。
主按钮：先看账户诊断
次按钮：仍要卖出
```

#### 亏损状态卖出

```text
标题：现在卖出，可能锁定亏损
正文：当前策略仍处于正常波动区间，若不是急需用钱，可以先查看持有建议和调仓方案。
主按钮：查看持有建议
次按钮：继续卖出
```

#### 费用影响

```text
标题：卖出前，先确认费用影响
正文：本次卖出可能产生手续费，也会影响后续持有计划。建议确认成本后再继续操作。
主按钮：查看费用明细
次按钮：确认卖出
```

#### 目标计划影响

```text
标题：这笔卖出可能影响目标进度
正文：当前账户与长期目标仍有关联，卖出后可能降低目标达成概率。建议先看看调整方案。
主按钮：看看调整方案
次按钮：仍要卖出
```

#### 顾问陪伴

```text
标题：需要顾问帮你再看一眼吗
正文：如果是因为市场波动想卖出，顾问可以结合你的账户情况，给出更具体的持有或调整建议。
主按钮：联系顾问确认
次按钮：继续卖出
```

### 交互与动效

#### 按钮顺序

默认按钮顺序：

1. 主按钮：挽留 / 建议 / 诊断路径。
2. 次按钮：继续卖出路径。

主按钮视觉更强，但不能让次按钮难以识别。

#### 关闭与退出

弹窗不提供关闭按钮或拖拽条，用户通过按钮明确选择：

- 点击次按钮：进入原卖出流程。
- 点击主按钮：进入诊断、建议、调仓或顾问服务。

#### 按压与入场动效

按钮按压态统一：

```css
button:active {
  transform: scale(0.98);
}
```

底部弹窗出现时使用自底向上滑入 + 透明度：

```css
@keyframes sheetIn {
  from { opacity: 0; transform: translateY(100%); }
  to { opacity: 1; transform: translateY(0); }
}

.retention-modal {
  animation: sheetIn 0.28s cubic-bezier(0.22, 1, 0.36, 1) both;
}
```

动画时长控制在 `240–320ms`。

### 视觉方向

#### 推荐视觉

可以使用：

- 折线图玻璃卡片。
- 账户诊断小卡片。
- 投顾建议图标。
- 目标进度小图形。
- 柔和金融数据卡。
- 抽象波动曲线。
- 小船、灯塔、指南针等「陪伴和方向」隐喻，但要简洁。

#### 避免视觉

避免使用：

- 夸张金币、红包、收益爆炸图。
- 过度营销的人物大表情。
- 低幼 IP 或玩具感插画。
- 大面积绿色涨跌图。
- 恐吓式红色警告画面。
- 复杂背景装饰，导致正文难读。

## Technical Implementation

### HTML

输出单文件 HTML，内嵌 CSS；使用语义化结构；风险提示必须可读。

**复制** [`../assets/templates/retention-sheet.html`](../assets/templates/retention-sheet.html)，只改主题色变量、标题与正文。不要从零手写 `:root`，不要使用 `pt` / `ink-*`。

### CSS

- YAML token 必须映射为 `:root` CSS variables。
- CSS 结构顺序：tokens → reset/base → layout → components → animation → responsive。
- 使用 Flexbox；弹窗固定 `align-items: flex-end`。

### Accessibility

- 弹窗容器使用 `role="dialog"` 和 `aria-modal="true"`。
- 标题使用 `aria-labelledby` 关联。
- 主按钮和次按钮点击区域高度不低于 `44px`。
- 文本颜色对比度要足够，尤其是在浅黄、浅紫渐变背景上。
- 不要仅靠颜色表达风险或收益，需要配合文字说明。

## Do's and Don'ts

### Do

- 使用 `375 × 812px` 作为 App 设计基准。
- 固定为底部弹窗：全宽贴底、顶部圆角 `24px`、自底滑入。
- 弹窗高度自适应，内容超出时内部滚动，最大高度 `min(88vh, 680px)`。
- 使用 5 组主题渐变之一，方向统一自上而下。
- 标题使用 `24px` 并**固定居中**（`text-align: center`）。
- 正文使用 `15px` 并**固定左对齐**（`text-align: left`），辅助说明使用 `11px` 并**固定左对齐**。
- 主按钮使用品牌蓝，承接“查看建议 / 账户诊断 / 调仓方案”。
- 保留清晰的「仍要卖出」路径。
- 用真实影响解释挽留，不要只写情绪化劝阻。
- 将金融图形做轻、做少、做清楚。

### Don't

- 不要隐藏或弱化继续卖出路径。
- 不要把弹窗做成居中悬浮卡片或强营销活动卡。
- 不要使用恐吓式文案，例如“现在卖出一定会亏”。
- 不要承诺收益或暗示保本。
- 不要使用大面积绿色。
- 不要在弹窗卡片上添加灰色硬描边。
- 不要添加关闭按钮（×）或顶部拖拽条 / Home 指示条。
- 不要把标题左对齐。
- 不要把正文居中或右对齐。
- 不要把辅助说明居中或右对齐。
- 不要把标题写得过长。
- 不要塞入超过 3 条证据说明。
- 不要出现复杂表格、完整走势图或密集数据。
- 不要使用纯黑遮罩或高压迫暗色背景。

## Responsive Behavior

虽然基准为 `375 × 812px`，但 HTML 生成时应允许轻微适配：

```css
.app-shell {
  width: min(100vw, 375px);
  min-height: 812px;
}
```

小屏规则：

- 宽度小于 360px 时，内容区内边距左右可降为 `20px`。
- 标题保持 24px，若溢出可降为 22px。
- 插图高度优先压缩。
- 按钮高度不得低于 44px。

高屏规则：

- 不要把弹窗无限拉高，仍受 `min(88vh, 680px)` 约束。
- 信息卡可以增加留白，但主结构不变。
- 底部仍贴边对齐，不改为居中弹窗。

## Output Requirements

### Default Output

当用户要求生成卖出挽留弹窗 / HTML 原型时，默认输出：

1. 完整单文件 HTML（`375 × 812` 画布 + 底部弹窗）。
2. 内嵌 CSS variables 与主题渐变。
3. 主次按钮、风险提示与辅助说明。
4. 无关闭按钮、无顶部拖拽条。

### Quality Bar

生成完成后逐项检查：

- [ ] 页面尺寸是否基于 `375 × 812px`。
- [ ] 弹窗是否为底部弹窗（全宽贴底、`align-items: flex-end`）。
- [ ] 弹窗顶部圆角是否为 `24px`，底部是否为 `0`。
- [ ] 是否**未出现**关闭按钮和顶部拖拽条（`sheet-handle`）。
- [ ] 弹窗是否高度自适应，最大高度不超过 `min(88vh, 680px)`。
- [ ] 渐变方向是否为自上而下。
- [ ] 是否使用 5 组指定渐变色之一。
- [ ] 标题是否为 `24px` 且**固定居中**（`text-align: center`）。
- [ ] 正文是否为 `15px` 且**固定左对齐**（`text-align: left`）。
- [ ] 辅助说明是否为 `11px` 且**固定左对齐**。
- [ ] 主按钮是否使用且慢品牌蓝。
- [ ] 是否保留清晰的「仍要卖出」按钮。
- [ ] 是否避免收益承诺和恐吓式文案。
- [ ] 是否避免大面积绿色与灰色硬描边。
- [ ] 是否符合 qieman ui design skill 的基础规范。

## Iteration Guide

1. 判断场景：波动、亏损、费用、目标影响、顾问陪伴。
2. 选择主题渐变：Blue / Yellow / Purple / Red / Orange。
3. 生成**固定居中**的 24px 标题，表达核心提醒。
4. 生成 1–3 行 15px **左对齐**正文，解释具体影响。
5. 生成最多 3 条证据或替代方案；设置主次按钮与 11px 风险提示。
6. 检查尺寸、圆角、无关闭按钮，并确认已叠加 L0 `qieman-ui-design`。
7. 先固定弹窗骨架，再调整文案和主题色。
8. 主题色只在 5 组渐变中选择，不额外发明新渐变。
9. 用户反馈「太营销」时减少插图和夸张数字；反馈「像阻断」时提升次按钮可见性。

## Known Gaps

- 本分册不定义完整交易链路，只定义卖出前弹窗。
- qieman design sell popup 不处理交易合规条款全文展示；如需展示长条款，应跳转二级页面或底部弹层。
- qieman design sell popup 不定义真实投顾建议算法，仅定义建议内容的视觉与文案呈现方式。
- qieman design sell popup 不适用于 PC、H5 长页面或全屏交易确认页。
