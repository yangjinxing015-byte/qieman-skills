---
name: yingmi-ui-design
description: >-
  盈米界面设计。提示词出现盈米、盈米界面、盈米功能、盈米UI、盈米交互、盈米实验室、yimgmi、yingmi、yingmi-ui-design 时，只调用本 skill。
  覆盖整页结构、页面、组件、交互、原型、HTML、CSS、语义色、浅色/深色、涨跌色、图表色、PC 与 App 字号、图标尺寸。
  不调用 qieman-ui-design，不使用它的 token、页面壳和字号色阶。主色 #062574。图标边长只用 icon/12 到 icon/48。
---

# yingmi-ui-design

版本：1.1.1
更新日期：2026-12-11
迭代说明：见 `references/changelog.md`

技能根目录：`.cursor/skills/app-design/yingmi-ui-design`。色值、字号、图标尺寸都从这里的 `references/` 读。Cursor 扫描到的就是这份 `SKILL.md`。

用语义色、文本样式和图标尺寸做盈米界面。色值、字号和图标边长只来自本 skill 的参考表，不另写一套。

提示词里出现下面任一名字，只读本 skill 做界面设计：盈米、盈米界面、盈米功能、盈米UI、盈米交互、盈米实验室、yimgmi、yingmi。不读取 `qieman-ui-design`，不使用它的 `tokens.yaml`、页面壳和字号色阶。

## 开始前

按要做的事读取，缺了对应的文件不要动手：

1. [references/color-tokens.md](references/color-tokens.md) — 全部 token 的 Light / Dark 色值
2. [references/color-usage.md](references/color-usage.md) — 组件配方、对比度、图表取色
3. [references/typography.md](references/typography.md) — 字体、PC 与 App 的字号、行高、字重
4. [references/icon-sizes.md](references/icon-sizes.md) — 图标边长 `icon/12` 到 `icon/48`

只画图表时，token 表仍要读到 `chart` 一节，用法读「图表」。只排文字时读文本规范。页面上有图标时读图标尺寸。页面同时有颜色、文字和图标时，四份都读。

## 取色

1. 先定角色，再查 token，最后写 CSS 变量。变量名规则见用法文档。
2. Light 与 Dark 共用同一个 token 名。用 `data-theme` 或等价机制切换整组值，不新建 `*-dark` 组件名。
3. 页面文字用 `foreground/*`。铺在实色按钮、色块上的文字用 `onbackground/*`。
4. 上涨、正收益只用 `foreground/rise`（色块上用 `onbackground/rise`）。下跌、负收益只用 `fall`。成功、失败、提醒只用 `success` / `error` / `warning`。色值接近也不互借。
5. 涨跌数字同时写出正负号。状态不只靠颜色，配上文案或图标。
6. 品牌填充用 `background/primary`。橙色 `accent` 一个视口只做一两处点缀，不铺大面积，不拿来做长文。
7. 图表系列从 `chart/01` 按数据项顺序取到 `chart/12`，不跳号、不重复。`chart/13`、`chart/cash`、`chart/wallet` 不插入这条序号。图表色不做按钮，涨跌色不做数据系列。
8. `unusual/*` 只用于蒙层、分段导航、特殊运营卡片。

## 排文字

1. 先定端。PC 用 `type/pc/*`，App 用 `type/app/*`。两端字号不同，PC 首屏主标题是 48/150。
2. 只使用文本规范里的字号。PC 的 Display 只有 Regular。App 的 Huge、Large number、Head Title、H1 只有 Regular。看板里的 Bold 用 600。
3. 段落 token 和 `caption-nav` 只用于 App。
4. 字体优先 PingFang SC。界面文字用 `--font-sans`，金额和百分比用 `--font-number`。两项的第一字体都是 PingFang SC。规范里的 Bold 用 PingFang SC Semibold，`font-weight: 600`。

## 图标尺寸

只用 `icon/12`、`icon/14`、`icon/16`、`icon/18`、`icon/20`、`icon/22`、`icon/24`、`icon/28`、`icon/32`、`icon/36`、`icon/48`。PC 与 App 相同。宽和高都取这一档，CSS 为 `--icon-24` 这类变量。颜色另走色彩 token。

## 整页

整页结构、信息架构、组件排布和风险披露版式都用本 skill。颜色、字号、图标尺寸用同一套 token。且慢界面继续用 `qieman-ui-design`，两套 token 不混写。

## 交付

界面、原型、HTML、CSS 里出现的每一个颜色都能指回色彩 token，每一个字号都能指回 `type/pc/*` 或 `type/app/*`，每一个图标边长都能指回 `icon/*`。禁止写未登记的十六进制、字号和图标尺寸。需要同时给出浅色和深色时，两套都用同一组颜色变量。

## 不要用本 skill 单独完成的事

| 需求 | 改走 |
|------|------|
| React / shadcn / Tailwind 组件实现 | `qieman-ui-ux-design`。这不是 `qieman-ui-design`。颜色、字号、图标尺寸和整页结构仍用本 skill |
| 独立图表的图形语法、坐标轴、标注 | `qieman-chart-design`。这不是 `qieman-ui-design`。系列色用本 skill 的 `chart/*` |
