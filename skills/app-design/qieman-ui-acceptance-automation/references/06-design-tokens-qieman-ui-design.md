# qieman-ui-design Token 依赖

本文件引用已有 `qieman-ui-design` 原始 SKILL 中可核实的 Token，默认仅作为视觉校验依据，避免对主题不明确的元素强制用同一颜色。

## 原始源可核实的主要项目

- `brand-primary` = `#1B88EE`；pressed = `#0F78D4`，focus = `#1580E0`。
- `surface-page` = `#F9FAFB`，`surface-card` = `#FFFFFF`。
- `text-primary` = `#333333`，`text-secondary` = `#606060`，`text-tertiary` = `#999999`。
- `border-default` = `#D8D8D8`。
- 圆角：`xs=4px, sm=8px, md=12px, lg=20px, xl=24px, pill=9999px`。
- 间距：`xxs=4px, xs=8px, sm=12px, md=16px, lg=24px, xl=32px, xxl=48px, section=64px`。
- 标准正文字号 16px；常用标题 18/20/24px；数字使用 MiSans 等字族。

这些数值摘录自用户已有的 `qieman-ui-design` SKILL（2026-09 版本）。完整规范未作为原文件放入此交付，后续可替换 `rules/design-tokens-qieman-ui-design.json` 与引用。该规则对暗黑模式不生硬套用浅色 Token。

## 验证实现

本 V1 的自动执行重点是页面级差异，Token 文档目前用作人工/AI 复核上下文，**尚不支持所有 DOM 元素与 Figma Variables 的自动语义映射**。不要在报告中标注“Token 逐项已全部检查”。
