# 迭代说明

对比商店历史包 `qieman-ui-design` v1.0.0 与本地现行版。

## 2026-12-14 · 1.3.2 手绘图层绑定变量

相对 1.3.1，Figma 落稿时手绘 UI 与组件实例一样，必须绑定组件库已有的字体变量和颜色变量。不写十六进制，不用裸 fontName。库里没有对应变量时停下说明。

## 2026-12-11 · 1.3.1 报告入口改名

相对上一版：`page-patterns.md` 里家庭财富报告的叠加技能从 `qieman-ppt-design` 改为 `ppt-design`。

## 2026-12-11 · 1.3.0 去掉旧目录

`qieman-sell-popup-design` 目录已删除。卖出挽留只留在本 skill 的 `references/sell-popup.md`，技能列表不再单独出现这一项。

## 2026-12-11 · 1.3.0 卖出挽留弹窗并入

卖出挽留、赎回确认、退出策略、营销类底部弹窗并入本 skill。规范在 `references/sell-popup.md`，增量 token 在 `references/sell-popup-tokens.yaml`，页面壳在 `assets/templates/retention-sheet.html`。提示词出现这些弹窗时读本 skill 即可，不再单独读 `qieman-sell-popup-design`。

## 2026-12-10 · Icon 尺寸变量

`icons.sizes` 写入 12、14、16、18、20、22、24、28、32、36、48。`sm` / `md` / `lg` / `xl` 仍指向 16 / 20 / 24 / 32。

## 2026-12-09 · 只同步字体

字号色阶（token 名、字号、行高、字距、组件引用）保持原表。字体栈改为 PingFang SC 优先，回退 Hiragino Sans GB、Noto Sans SC、Microsoft YaHei、system-ui。不打包字体文件。数字与正文同一字体，金额用 `tabular-nums`。`font-synthesis: none`；表内 700 落地写成 Semibold 600。

## 2026-09-24 · 画布含 App 与 PC

L0 画布从「仅 375」改为三档，细则 [`canvas.md`](canvas.md)：

| 端 | 尺寸 | 壳 |
|----|------|-----|
| App | 375 × 812px | `assets/templates/app-shell.html` |
| PC 默认 | 1440 × 900px | `assets/templates/pc-shell.html` |
| PC 大屏 | 1920 × 1080px | 同一壳加 `is-fhd`；内容 1440 居中 |

未指定端用 App；未指定 PC 档用 1440×900。禁止把 375 稿等比放大到桌面。Token 增加 `{canvas.*}`、`{spacing.pc-safe}`、`{spacing.pc-safe-wide}`。

## 2026-09-20 · SKILL.md 结构

按 Claude 官方 skill 结构重排正文（规则未改）：基本信息（name / 描述 / 作者 / 版本 / 更新日期 / 迭代说明）→ 调用 → 概述 → 什么时候使用 → 层级关系 → 执行流程 → 框架（目录 + Token + 组件 + 硬约束）→ 资源。

## 2026-09-15 · 相对商店 v1.0.0

历史描述原文：

> 且慢 / 盈米金融 App UI 基座（L0）：设计 token、通用组件、单文件 HTML 原型。… For 弹窗/卖出挽留 also read qieman-sell-popup-design; for 独立图表 read qieman-chart-design …

### 描边修复

历史包未写清白卡描边，Agent 常在灰底 `{colors.surface-page}` 上给白卡加 `1px #D8D8D8` 边。

本次硬约束：

- 灰底上的白卡 **不要描边**，用 `{shadow.card-soft}` 浮起。
- 描边只留给表格、输入框、白底上的嵌套块。
- `app-shell.html` 卡片改为 `border: none`；`components.md` / `layout.md` / `output-checklist.md` 同步。

### 新增盈米 AI 开放平台 logo（OAP）

目录：`assets/logos/盈米AI开放平台logo/`。

| 文件 | 用途 |
|------|------|
| `OAP-默认.svg` | 透明图形标 |
| `OAP-圆形-白色背景.svg` / `OAP-圆形-彩色背景.svg` | 圆形应用图标 |
| `OAP-方形-白色背景.svg` / `OAP-方形-彩色背景.svg` | 圆角方标 |
| `OAP-组合-light.svg` / `OAP-组合-Dark.svg` | 浅底 / 深蓝底横版组合标 |

主色 `#FF5000` / `#123180`，**不要改成且慢蓝**。且慢 App 页眉仍用且慢标，不用 OAP。

### 新增 AI 小顾应用图形

目录：`assets/logos/AI小顾 logo/`。与营销拟人 IP（`qieman-ip-visual-design`）分开，本层只放 App 头像 / 入口图。

- 组合标：`AI 小顾-Combination.svg`
- Style1：默认头像（扁平 / 3D / 光晕）
- Style2：耳机客服态
- line：线稿小图标
- Background：已带圆底 / 方底的入口切图

默认头像 `Style1-01`，客服 `Style2-01`，列表图标 `line-01`。不手绘、不改五官。细则见 [`logos.md`](logos.md)。

### 其他

| | 历史 v1.0.0 | 本次 |
|--|-------------|------|
| 分层 | 自称「基座」，未强制先读 foundation | `extends: qieman-foundation`，先读底层再落 token |
| Logo 目录 | 扁平堆在 `assets/logos/` | 按 `且慢logo/` `盈米logo/` `组合logo/` `盈米AI开放平台logo/` `AI小顾 logo/` 归位 |
| 导航 | Toast / Tab / 底栏标为缺口 | 新增 `references/navigation.md`，壳里补齐 |
| 路由 | 三条 | 四条（含 React / shadcn UI·UX） |
