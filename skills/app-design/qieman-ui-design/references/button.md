# 移动端按钮 · 组件案例

设计稿：[Qieman Design Mobile · 按钮](https://www.figma.com/design/jflpIzZBUNd9HbH70guNFV/%F0%9F%8C%9FQieman-Design-Mobile?node-id=22008-192900)（`22008:192900`）。组件名 `按钮`，母版 `母版/bnt`。

落地数值以本文件 + [`tokens.yaml`](tokens.yaml) 为准。状态不全时叠 foundation [`button-system.md`](../../../qieman-foundation/references/components/button-system.md)。

## 何时用哪一档

| 场景 | Figma 组合 | L0 token |
|------|------------|----------|
| 页内 / 吸底 **唯一主操作** | `color=primary` `variant=solid` `size=large` `rounded=on` `full width=on` | `{components.button-primary}` |
| 次操作、与主按钮并排 | `primary` + `outline` 或 `faded`，同尺寸 | `{components.button-secondary}` / `{components.button-faded}` |
| 协议、查看更多 | `variant=text` | `{components.text-link}` / `{components.button-text}` |
| 卡片内操作 | `size=medium` | `{components.button-md}` |
| 筛选旁、工具条 | `size=small`（视觉 31px，热区仍 ≥ 44px） | `{components.button-sm}` |
| 深蓝 / 品牌海报上的按钮 | `color=inverse` | `{components.button-inverse}` |
| 危险确认（卖出 / 删除） | `color=warning`，**不得**当页上唯一主按钮 | `{components.button-warning}` |
| 主标题 + 辅文（费用 / 到账） | `variant=double solid` 或 `double outline`，`rounded=off` | `{components.button-double}` |
| 图标 + 文案弱操作 | `variant=icon left of text` | `{components.button-icon-text}` |

一页只突出一个 `solid` + `primary`。移动端不以 hover 为核状态。

## 属性（Figma variants）

| 属性 | 取值 |
|------|------|
| `color` | `primary` · `warning` · `inverse` · `neutral` |
| `variant` | `solid` · `faded` · `outline` · `text` · `double solid` · `double outline` · `icon left of text` |
| `size` | `small` · `medium` · `large` |
| `status` | `default` · `disable` |
| `rounded` | `on`（胶囊）· `off`（小圆角） |
| `full width` | `off`（Hug）· `on`（拉满容器） |

App 默认：`rounded=on`。双行按钮稿面是 `rounded=off`。直角档只在稿明确 `rounded=off` 时用。

## 尺寸

| size | 高度 | 水平 / 垂直 padding | 字号 / 行高 | Figma 文本样式 |
|------|-----:|---------------------|-------------|----------------|
| small | 31px | `{spacing.lg}` 24 / `{spacing.xxs}` 4 | 13 / 23 | PingFang SC Regular |
| medium | 39px | `{spacing.xl}` 32 / `{spacing.xs}` 8 | 15 / 23 | Body 3 / Regular |
| large | 49px | `{spacing.xl}` 32 / `{spacing.sm}` 12 | 17 / 25 | Body 1 / Regular |

- 字重稿面为 **Regular 400**，不要写成 600。
- 字色与底色垂直水平居中；图标与文字间距 **4px**（`icon left of text` 为 **8px**，图标 24px）。
- `full width=on`：宽度 100%，高度仍按 size。
- small / medium 视觉高度 &lt; 44px 时，外扩热区到 44px，不要把按钮本身拉高变形。

## 圆角

| `rounded` | Token | 值 |
|-----------|--------|-----|
| `on` | `{rounded.pill}` ← Figma `Radius/Circular` | 999px |
| `off` | `{rounded.xs}` ← Figma `Radius/Small` | 4px |

## 颜色 × 变体

映射到本层 token，组件里不写 hex。

| color | variant | 背景 | 描边 | 文字 |
|-------|---------|------|------|------|
| primary | solid | `{colors.brand-primary}` `#1B88EE` | 0.5px `{colors.border-primary}` | `{colors.on-primary}` |
| primary | faded | `{colors.brand-primary-faded}` `#F0F6FF` | 无 | `{colors.brand-primary}` |
| primary | outline | 透明 | 1px `{colors.border-primary}` | `{colors.brand-primary}` |
| primary | text | 透明 | 无 | `{colors.brand-primary}` |
| warning | solid | `{colors.semantic-error}` `#FA440C` | 0.5px 同色 | `{colors.on-primary}` |
| warning | faded | `{colors.semantic-error-faded}` `#FEEDE9` | 无 | `{colors.semantic-error}` |
| warning | outline | 透明 | 1px `{colors.semantic-error}` | `{colors.semantic-error}` |
| warning | text | 透明 | 无 | `{colors.semantic-error}` |
| inverse | solid | `{colors.surface-card}` 白 | 无 | `{colors.brand-primary}` |
| inverse | faded | 白 20% 透明（深蓝底上） | 无 | `{colors.on-primary}` |
| inverse | outline | 透明 | 1px 白 | `{colors.on-primary}` |
| inverse | text | 透明 | 无 | `{colors.on-primary}` |
| neutral | solid | `{colors.text-tertiary}` `#999999` | 无 | `{colors.on-primary}` |
| neutral | faded | `{colors.surface-card-muted}` | 无 | `{colors.text-primary}` |
| neutral | outline | 透明 | 1px `{colors.border-default}` | `{colors.text-primary}` |
| neutral | text | 透明 | 无 | `{colors.text-secondary}` |

`inverse` 只放在深蓝 / 品牌海报底上，浅灰 App 页不要用。

## 状态

| status | 规则 |
|--------|------|
| default | 上表原色 |
| disable | 整钮 `opacity: 0.4`；solid 底改 `{colors.text-tertiary}` `#999`，字仍白。不可再降低对比后假装可点 |
| pressed（落地补，稿未单列） | 主色用 `{colors.brand-primary-pressed}`，`scale(0.98)` |
| focus（键盘） | 2px `{colors.brand-primary-focus}` 轮廓，offset 2px |

## 双行按钮

`variant=double solid` / `double outline`，仅 `size=large`，默认 `rounded=off`。

- 高度 48–49px，水平 padding 32px。
- 主文：15 / 23 Regular，`{colors.on-primary}`（outline 时为主色）。
- 辅文：12 / 20 Regular，同色 `opacity: 0.5`。写费用、到账时间、风险短句。
- 交易确认优先双行，不要把费用藏进按钮外的浅灰里又不再读。

## 图文按钮

`variant=icon left of text`：无底无边。24px Remix `-line` + 15 Medium 主色字，间距 8px。用于「联系助理」等弱操作，不替代主按钮。

## 组合

```text
吸底： [次 outline / faded]  [主 solid primary large 全宽]
或：    [主 solid large 全宽]
        [text 次操作]
```

卖出 / 赎回 / 删卡：先说明，再用 `warning`，不要大红实心当首页主 CTA。细则见 foundation 按钮体系。

## HTML 落地（主操作）

从 `app-shell.html` 的 `.btn-primary` 改，不要从零写。

```html
<button class="btn-primary" type="button">确认配置</button>
```

```css
.btn-primary {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  min-height: 49px;
  padding: 12px 32px;
  background: var(--brand-primary);
  color: var(--on-primary);
  border: 0.5px solid var(--border-primary);
  border-radius: var(--radius-pill);
  font-size: 17px;
  font-weight: 400;
  line-height: 25px;
}
.btn-primary:active {
  background: var(--brand-primary-pressed);
  transform: scale(0.98);
}
.btn-primary:disabled {
  background: var(--text-tertiary);
  border-color: transparent;
  opacity: 0.4;
}
```
