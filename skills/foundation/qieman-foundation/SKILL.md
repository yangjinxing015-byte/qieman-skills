---
name: qieman-foundation
layer: foundation
version: 1.2.2
description: >-
  且慢设计基础层：品牌、Design Token、UI 组件、金融合规（原 qieman-brand-guidelines +
  qieman-design-token-system + qieman-ui-design-system + qieman-financial-compliance-guidelines）。
  Use when the user asks for 且慢品牌、品牌调性、视觉语言、禁用风格、设计 Token、Figma Variables、
  CSS Variables、--qdm-*、UI 组件规范、Button/Card/Form/Tab/Toast、无障碍、金融合规、
  风险披露、禁用词、收益展示、私募、AI 投顾，或要从 Figma 组件库创建真实组件实例.
  L0 qieman-ui-design extends this skill: always read qieman-foundation first, then L0 for 375 App HTML
  (tokens.yaml + app-shell). This skill does not replace legal review.
---

# qieman-foundation

- [基本信息](#基本信息)
- [调用](#调用)
- [概述](#概述)
- [什么时候使用](#什么时候使用)
- [层级关系](#层级关系)
- [执行流程](#执行流程)
- [框架](#框架)
- [Figma 组件自动调用](#figma-组件自动调用)
- [资源](#资源)

## 基本信息

| 字段 | 值 |
|------|-----|
| **name** | `qieman-foundation`（与文件夹同名） |
| **描述** | 且慢设计基础层：品牌、Design Token、UI 组件全量、金融合规（四份旧 skill 已合并） |
| **作者** | 且慢设计 |
| **版本** | `1.2.2` |
| **更新日期** | 2026-12-14 |
| **迭代说明** | [`references/changelog.md`](references/changelog.md) |
| **层级** | 基础层 · `foundation` |
| **分类** | `foundation` |
| **规范** | 本文件 `SKILL.md` + `references/` + `assets/` |
| **合并自** | brand / token / ui-design-system / compliance |
| **Token 全量** | `--qdm-*` · [`assets/tokens/css-variable/qieman-tokens.css`](assets/tokens/css-variable/qieman-tokens.css) |
| **下游** | [`qieman-ui-design`](../../app-design/qieman-ui-design/SKILL.md)（L0，`extends` 本层） |

本 skill **不替代法务审核**。

## 调用

先读本层硬约束，再按意图打开对应 `references/` 子目录。做 App HTML 时读完本层再读 L0。

```bash
npx openskills read qieman-foundation
```

```bash
# 375 App 原型：本层 + L0
npx openskills read qieman-foundation
npx openskills read qieman-ui-design
```

不要一次载入全部 references。

## 概述

`qieman-foundation` 是且慢设计 skill 的 **底层基座**，`name` = 文件夹名。合并原四份 skill：品牌调性、Design Token、UI 组件体系、金融合规。

本层管 **气质、禁区、合规、`--qdm-*` 全量与 Light/Dark**。不直接产出 375 页面壳；App 落地仍走 L0 `tokens.yaml` + `app-shell.html`。

冲突时：**品牌禁区与金融合规以本层为准**；375 HTML 色值 / 字号 / 间距以 L0 `tokens.yaml` 为准。

**核心设计气质**

- 专业可信 · 温和克制 · 长期陪伴 · 买方投顾 · 安放财富。
- 不刺激交易：禁 FOMO、恐吓、催单。
- 金融易懂：结论先行，口径清晰。
- 克制专业：不靠厚重装饰。
- 唯一行动色 `{品牌蓝}` `#1B88EE`。页底 `#F9FAFB`，标题 `#333333`，辅助 `#999999`。

## 什么时候使用

**用本 skill**

- 且慢品牌、品牌调性、视觉语言、禁用风格、文案语气
- 设计 Token、Figma Variables、CSS Variables、`--qdm-*`、Light/Dark
- UI 组件规范、Button / Card / Form / Tab / Toast、无障碍、交易组件、AI 组件
- 在 Figma 里调用且慢或盈米组件库的真实实例
- 金融合规、风险披露、禁用词、收益展示、私募、AI 投顾
- 任何且慢 / 盈米金融产出的前置硬约束（先本层，再叠场景 skill）

**不要单独用本 skill**

| 需求 | 改走 |
|------|------|
| 375 App HTML / 表单 / 列表 / 复盘 / 看板 | 本层 + `qieman-ui-design` |
| 弹窗、卖出挽留 | 本层 + L0，并读 `qieman-ui-design` 的 `references/sell-popup.md` |
| 独立图表 | 本层 + L0 + `qieman-chart-design` |
| React / shadcn / Tailwind | 本层 + L0 + `qieman-ui-ux-design` |
| 营销 H5 / VIP / PPT / 财富报告 | 本层 + L0 + 对应场景 skill |
| 法务结论、牌照口径终审 | 本层只给表达边界，**不替代法务** |

## 层级关系

```text
qieman-foundation                 气质 / 禁区 / 合规 / --qdm-*
└── qieman-ui-design (L0)         375 HTML 的 px token + 页面壳
    ├── references/sell-popup.md   卖出挽留弹窗（在 qieman-ui-design 内）
    ├── qieman-chart-design (L2)
    └── qieman-ui-ux-design (L2)
营销 / 报告域仍先本层 + L0，再叠各自 skill
```

| 本层 | L0 / 场景包 |
|------|-----------|
| 品牌禁区、文案语气、`--qdm-*` 全量 | L0 `qieman-ui-design` **extends 本 skill**；375 落地数值以 L0 `tokens.yaml` 为准 |
| 组件全量状态 | L0 组件速查不够时读本层 `references/components/` |
| 合规 | 所有金融 HTML / H5 / 报告必须叠加本层 `references/compliance/` |

冲突：落地数值 → L0；品牌禁区与合规 → 本层。全库目录 → [`../../README.md`](../../README.md)。

## 执行流程

1. **定意图**（可叠加）：品牌审查 / Token / 组件体系 / 金融文案合规。
2. **只读对应 `references/` 子目录**，不要一次载入全部。落到 Figma 时按 [Figma 组件自动调用](#figma-组件自动调用) 执行。
3. 产出金融内容时，**必须再读合规**（见 [资源](#资源)），并过 [送审前清单](#送审前清单)。
4. App 原型落地仍用 L0 `tokens.yaml` + `app-shell.html`；本层 `--qdm-*` 用于设计系统建设与跨端变量。

## 框架

官方 skill 三层：`SKILL.md`（流程）→ `references/`（按需读）→ `assets/`（复制或对照，不整份载入上下文）。

```text
qieman-foundation/
├── SKILL.md
├── references/
│   ├── brand/           调性 / 视觉 / 禁用
│   ├── tokens/          --qdm-* 全量 / Light Dark
│   ├── components/      按钮 / 卡 / 表单 / 交易 / AI / 无障碍 / 组件索引 / 分类
│   ├── figma/           组件库来源 / 逐节点链接 / 画板规则 / 扫描原文 / 扫描报告
│   └── compliance/      风险 / 禁用词 / 收益 / 私募 / AI 投顾
└── assets/
    ├── tokens/          CSS / JSON / Figma Variables
    ├── logos/
    ├── components/
    └── compliance/      正反文案样例
```

### 品牌

关键词：专业可信 · 温和克制 · 长期陪伴 · 买方投顾 · 安放财富。

- 不刺激交易：禁 FOMO、恐吓、催单。
- 金融易懂：结论先行，口径清晰。
- 克制专业：禁纯黑主视觉、低幼卡通、金币堆、握手楼。
- 唯一行动色 `{品牌蓝}` `#1B88EE`。金融场景不大面积用绿。
- 文案顺序：结论 → 原因 → 风险边界 → 下一步。

分册：`brand-personality.md` `visual-language.md` `color-system.md` `typography.md` `photography-style.md` `illustration-style.md` `tone-of-voice.md` `forbidden-style.md`。

### Token

```text
Primitive → Semantic → Component → 场景 UI
```

- 业务 UI 优先语义 Token，禁止组件里硬编码 hex。
- CSS：`--qdm-scale-*` / `--qdm-color-*` / `--qdm-unit-*` / `--qdm-shadow-*` / `--qdm-component-*`。
- Light / Dark 共用 Token 名，只换值。
- App 落地字号以 L0 `qieman-ui-design` `tokens.yaml` 为准；本层是变量全量版。
- App / Web（PC）页面字体：正文与数字均优先 `PingFang SC`，Windows 回退 `Microsoft YaHei`。不要用 Inter / DIN / MiSans 当页面主字体。

分册：`color-token.md` `typography-token.md` `spacing-token.md` `radius-token.md` `shadow-token.md` `component-token.md` `theme-token.md`。

### 组件

- 状态写全：default / pressed / focused / disabled / loading / error / success / warning。
- 主操作唯一、次操作更弱；触控 ≥ 44px。
- 金融组件必须露出风险、费用、时间、数据来源。
- 图标默认 Remix `-line`；AI 组件须说明数据来源与不确定性。
- 底部挽留弹窗读 `qieman-ui-design` 的 `references/sell-popup.md`，不要在本层临时发明。

分册：`component-principles.md` `button-system.md` `card-system.md` `form-system.md` `navigation-system.md` `feedback-system.md` `transaction-components.md` `ai-components.md` `icon-library.md` `accessibility.md` `token-mapping-summary.md`。

Figma 调用索引另见 `components.json`、`component-guide.md`、`component-categories.md`、`component-rules.md`、`component-mapping.json`。四张历史画板的边距、页面结构和业务对照在 `references/figma/` 的 `layout-rules.md`、`page-patterns.md`、`business-rules.md`。这些文件按名称检索，不整份载入。书面规范与扫描结果冲突时，以书面规范为准。

### Figma 组件自动调用

做且慢或盈米界面、并且要在 Figma 里落稿时，使用组件库中的真实实例。库地址、同步方式和扫描范围见 `references/figma/`。完整组件数据留在 `references/`，不写入本文件。

1. 根据产品需求识别业务场景和页面类型。
2. 按模块检索 `references/components/component-guide.md` 或 `component-mapping.json`。不要一次读取完整份 `components.json`。
3. 匹配组件名和变体。组件集 Key 用于导入组件集，变体 Key 只在 `variants[].variantKey`。
4. 通过 Figma 核对 Key、发布状态和属性。读不到的字段保持空，不编造。
5. 在目标文件创建真实组件实例。`published` 为 `UNPUBLISHED` 的组件不能跨文件调用。
6. 颜色、字号、间距和圆角绑定已有设计变量。变量原文在 `references/tokens/variables.json`、`styles.json`。与本层 Token 文档冲突时，以 Token 文档为准，差异见 `references/figma/scan-report.md`。
7. 手绘图层与组件实例同一要求。页面底、卡片、说明文字、描边等没有现成组件、必须自己画的部分，也绑定组件库已有的字体变量和颜色变量。颜色用语义变量（`foreground` / `background` / `border`），字体用库内文字样式或字体变量。不写十六进制，不用裸 `fontName` 代替。色阶变量作用域不含文字时，改绑语义色，不因此改成十六进制。库里没有对应变量时停下说明，不自造近似色。
8. 使用 Auto Layout 完成布局。
9. 检查实例仍关联原组件，且没有改动组件库主组件。

禁止自行绘制索引里已有的组件。禁止解除组件实例关联。禁止修改 Figma 主组件。禁止编造组件 Key。禁止手绘图层脱离组件库变量。

### 合规

立场：真实 · 准确 · 完整 · 克制 · 可解释 · 风险充分。

禁止：承诺收益 / 保本 / 无风险 / 预测未来业绩 / 片面历史业绩 / 隐藏风险提示 / 向不特定公众推私募 / 把 AI 包装成确定性投顾。

金融产出必须给出：合规风险判断、可用表达、需避免表达、风险提示位置。

### 送审前清单

- [ ] 气质 calm / trustworthy / professional；主色 `#1B88EE`
- [ ] 语义 Token，无随意 hex；风险字 ≥ 11px 可读
- [ ] 未承诺收益、保本、无风险、固定回报
- [ ] 业绩有口径、来源、区间；未弱化风险提示
- [ ] 未用「限时 / 席位 / 错过」制造过度紧迫
- [ ] 私募未面向不特定公众；AI 为解释型辅助
- [ ] 对照 `references/compliance/forbidden-words.md`

## 资源

按需读，不要一次全载。

| 何时 | 读 |
|------|-----|
| 像不像且慢、摄影 / 插画 / 文案语气、禁用风格 | [`references/brand/`](references/brand/) |
| Token 命名、`--qdm-*`、Light/Dark、Figma Variables | [`references/tokens/`](references/tokens/) · CSS [`assets/tokens/css-variable/qieman-tokens.css`](assets/tokens/css-variable/qieman-tokens.css) |
| Button / Card / Form / Nav / 交易 / AI / 无障碍 | [`references/components/`](references/components/) |
| 从 Figma 组件库创建实例 | `references/figma/sync-rules.md`，再按名称检索 `component-guide.md` 或 `component-categories.md` |
| 四张画板的边距、结构、业务对照 | `references/figma/layout-rules.md`、`page-patterns.md`、`business-rules.md` |
| 某个节点的 Figma 链接、原始扫描 | `references/figma/figma-links.json` 的 `links`、`scan-progress/` |
| 营销 H5 / 海报文案 | `compliance/marketing-compliance.md` + `risk-disclosure.md` + `forbidden-words.md` |
| 收益 / 业绩 / 图表 | `compliance/performance-display.md` + `risk-disclosure.md` + `forbidden-words.md` |
| 投顾话术 / 投资建议 | `compliance/investment-expression.md` + `risk-disclosure.md` |
| AI 小顾 | 上述 + `compliance/ai-investment-guidelines.md` |
| 高净值 / 私募 | `private-fund-rules.md` + `marketing-compliance.md` + `risk-disclosure.md` + `forbidden-words.md` |
| Logo | [`assets/logos/`](assets/logos/) |
| 正反文案样例 | [`assets/compliance/`](assets/compliance/) |
| 375 App 落地 | [`qieman-ui-design`](../../app-design/qieman-ui-design/SKILL.md) |
| 对比上一版改了什么 | [`references/changelog.md`](references/changelog.md) |
