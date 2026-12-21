# foundation · 且慢设计基础层

基础层已合并为一份 skill：[`qieman-foundation`](qieman-foundation/SKILL.md)。

原先的 `qieman-brand-guidelines`、`qieman-design-token-system`、`qieman-ui-design-system`、`qieman-financial-compliance-guidelines` 都在这一份里。品牌、Design Token、组件规范和金融合规按 `references/` 下的 `brand`、`tokens`、`components`、`compliance` 读取。

```bash
npx openskills read qieman-foundation
```

375 App 页面壳和落地 token 仍走 `app-design/qieman-ui-design`。盈米界面走 `app-design/yingmi-ui-design`，不放在本层。本层不替代法务审核。

当前版本 `1.2.2`（2026-12-14）。迭代说明在 [`qieman-foundation/references/changelog.md`](qieman-foundation/references/changelog.md)。

Figma 组件索引在 `qieman-foundation/references/components/`，含分类表。库地址、逐节点链接、四张画板规则、原始扫描和扫描报告在 `qieman-foundation/references/figma/`。变量原文在 `qieman-foundation/references/tokens/variables.json` 与 `styles.json`，不覆盖已有 Token 文档。调用步骤见 `qieman-foundation/SKILL.md` 的「Figma 组件自动调用」。
