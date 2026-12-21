# 迭代说明

新记录写在旧条目上面。已有条目保留，不改写。

## 2026-12-14 · 1.2.2 手绘图层也绑定变量

相对 1.2.1，Figma 落稿时手绘的页面底、卡片、说明文字和描边也必须绑定组件库已有的字体变量和颜色变量。颜色用语义变量，字体用库内文字样式或字体变量。不写十六进制，不用裸 fontName。库里没有对应变量时停下说明，不自造近似色。`sync-rules.md` 同步了这一条。

## 2026-12-14 · 1.2.1 补齐 Figma 扫描文档

相对 1.2.0，把 `design-system/` 里尚未进入本 skill 的说明全部放入 `references/`。新增 `component-categories.md`、`layout-rules.md`、`page-patterns.md`、`business-rules.md`。`figma-links.json` 保留两个组件库来源，并写入 614 条逐节点链接。原始页扫描 90 个文件放入 `references/figma/scan-progress/`。`scan-report.md` 补上疑似重复、单页上限和未拿到的字段，原有的规范差异清单保留。`component-rules.md` 正文已包含画板观察，没有覆盖。书面 Token 和组件规范仍然不改。

## 2026-12-14 · 1.2.0 接入 Figma 组件自动调用

相对 1.1.1，补上且慢与盈米组件库的调用步骤。组件索引、历史画板映射、变量和样式原文按需放在 `references/`，不写入 `SKILL.md` 正文。扫描结果与已有 Token、按钮、间距、圆角规范不一致时只记差异，不覆盖原规则。

## 2026-12-11 · 1.1.1 卖出弹窗改指向

相对 1.1.0，只改调用指向。卖出挽留、赎回确认、退出策略弹窗改为读取 `qieman-ui-design` 的 `references/sell-popup.md`，不再单独指向 `qieman-sell-popup-design`。品牌、token 和合规正文没有改。

## 2026-12-10 · 1.1.0 补迭代记录

相对仓库 `1.0.0`（文件内日期 2026-09-20），规则正文没有改。版本号改为 `1.1.0`，更新日期改为 2026-12-10，并补上本文件。之后每次更新在这里追加一条。

## 2026-09-20 · 1.0.0 合并四份基础 skill

`qieman-brand-guidelines`、`qieman-design-token-system`、`qieman-ui-design-system`、`qieman-financial-compliance-guidelines` 收成 `qieman-foundation`。正文按基本信息、调用、概述、什么时候使用、层级关系、执行流程、框架、资源重排。品牌禁区与合规留在本层，375 落地仍走 L0。仓库在 2026-12-10 的 `d2cf190` 同步上去的就是这一版。

## 2026-09-09 · 四份旧 skill 入库

`ce9d9ab` 将上述四份 skill 放进 `foundation/`。合并前各自独立，没有统一的迭代说明。
