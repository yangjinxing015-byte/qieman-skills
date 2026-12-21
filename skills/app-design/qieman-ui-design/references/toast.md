# 移动端 Toast · 轻提示

设计稿：[Qieman Design Mobile · 轻提示](https://www.figma.com/design/jflpIzZBUNd9HbH70guNFV/%F0%9F%8C%9FQieman-Design-Mobile?node-id=474-10887)（`474:10887`）。组件状态名见下表。

落地数值以本文件 + [`tokens.yaml`](tokens.yaml) `{components.toast}` 为准。交互原则叠 foundation [`feedback-system.md`](../../../qieman-foundation/references/components/feedback-system.md)。

**不要再用深色底栏条。** 稿面是屏幕中央的白底 HUD，不是贴底的黑胶囊。

## 何时用哪一态

| Figma `状态` | 用途 | 图标 | 时长 |
|--------------|------|------|------|
| 成功 | 保存、复制、提交完成 | `ri-checkbox-circle-line` · `{colors.brand-primary}` | 1.5–2s |
| 成功双行文本 | 成功且需一行补充 | 同上 | 1.5–2s |
| 失败 | 请求失败、提交失败 | `ri-close-circle-line` · `{colors.semantic-error}` | 1.5–2s |
| 异常 | 业务异常、部分失败 | `ri-error-warning-line` · `{colors.semantic-warning}` | 1.5–2s |
| 进行中 | 操作尚未完成 | `ri-time-line` · `{colors.semantic-warning}` | 等到有结果再切成功/失败 |
| 加载 | 拉取中 | `ri-loader-4-line` 旋转 · `{colors.text-tertiary}` | 等到结束 |
| 默认 | 短句、无结果语义 | 无图标 | 1.5–2s |
| 默认双行文本 | 两行说明、无图标 | 无图标 | 1.5–2s |

一页同时只出现一个 Toast。`role="status"`。**不要**用 Toast 承载风险、费用、协议、交易确认。

## 结构

```text
白卡（居中）
  [24px 状态图标]     ← 默认 / 默认双行 没有
  [15 Regular 正文]   ← 可折行
```

| 项 | 值 | Token |
|----|-----|--------|
| 背景 | `#FFFFFF` | `{colors.surface-card}` ← `background/page/white` |
| 圆角 | 8px | `{rounded.sm}` |
| 内边距 | 16px 40px | `{spacing.md}` `{spacing.xxl}` |
| 图标与字间距 | 4px | `{spacing.xxs}` |
| 图标 | 24px | `{icons.sizes.lg}` |
| 正文 | PingFang Regular 15 / 居中 · `#606060` | `{typography.body-sm}` · `{colors.text-secondary}` |
| 投影 | Figma `投影/重` | `{shadow.toast-heavy}` |
| 描边 | **无** | 白卡靠阴影浮起 |

```text
{shadow.toast-heavy} =
  0 15px 32px rgba(0, 0, 0, 0.10),
  0 -2px 15px rgba(0, 0, 0, 0.04)
```

## 尺寸（Hug，勿拉满 375）

| 状态 | 稿面宽 × 高 |
|------|-------------|
| 成功 / 失败 / 异常 / 进行中 / 加载 | 140 × 81 |
| 默认 | 184 × 53 |
| 默认双行文本 | 184 × 74 |
| 成功双行文本 | 240 × 102 |

宽度随文案 hug，上限约 240px。双行才折行，单行短句不要硬折。

## 位置

屏幕 **水平 + 垂直居中**（相对 375 画布，不是贴底栏）。`z-index` 高于底栏与吸底按钮。不拦截点击（`pointer-events: none`）；加载态除外可挡住误触。

## 图标色（Figma 变量）

| 状态 | Figma | L0 |
|------|-------|-----|
| 成功 | `foreground/primary` `#1B88EE` | `{colors.brand-primary}` |
| 失败 | `foreground/error` `#FA440C` | `{colors.semantic-error}` |
| 异常 / 进行中 | `foreground/warning` `#EA9500` | `{colors.semantic-warning}` |
| 加载 | 中性转圈 | `{colors.text-tertiary}` |

图标用 Remix，不重绘、不引用 Figma 临时 SVG 地址。

## HTML 落地

```html
<div class="toast is-show" role="status">
  <i class="ri-checkbox-circle-line" aria-hidden="true"></i>
  <p>操作成功</p>
</div>
```

```css
.toast {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  max-width: 240px;
  padding: 16px 40px;
  background: var(--surface-card);
  color: var(--text-secondary);
  font-size: 15px;
  font-weight: 400;
  line-height: 1.4;
  text-align: center;
  border-radius: var(--radius-sm);
  box-shadow: var(--shadow-toast-heavy);
  z-index: 30;
  pointer-events: none;
}
.toast i {
  font-size: 24px;
  line-height: 1;
  color: var(--brand-primary);
}
.toast.is-error i { color: var(--semantic-error); }
.toast.is-warn i { color: var(--semantic-warning); }
.toast.is-loading i { color: var(--text-tertiary); animation: toast-spin 0.8s linear infinite; }
```

默认纯文字：不要空 `<i>`。加载 / 进行中不要用 `setTimeout` 当成功关掉。
