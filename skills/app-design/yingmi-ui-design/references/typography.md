# 文本规范

PC 与 App 各用一套 token，字号不同，按端取用，不互相套用。

目录：记法 · 字体 · PC · App · 用法

## 记法

看板上的 `48/150` 是字号 / 行高。

- 斜线后 ≥ 100：行高百分比。PC 的 `48/150` = 48px，`line-height: 1.5`。PC 的 Body M 是 `14/180` = 14px，`line-height: 1.8`。
- 斜线后 < 100：行高 px。只有 App 的 H2 是 `18/25` = 18px / 25px。
- 看板把 Medium 写成 Mudium。token 记为 `medium`。
- 行首的 Ag 是样张，不是字体名。

字重只这三档。字体是 PingFang SC 时，看板里的 Bold 用 Semibold：

| 写法 | PingFang SC | font-weight |
|------|-------------|-------------|
| Regular | Regular | 400 |
| Medium | Medium | 500 |
| Bold | Semibold | 600 |

PingFang SC 没有 700 的字重文件。写成 700 时浏览器会合成假粗体。`font-synthesis: none`。

PC 的 Display 没有拆字重，用 Regular。App 的 Huge、Large number、Head Title、H1 没有拆字重，用 Regular。App 底部导航只有 Regular。

## 字体

界面优先使用 PingFang SC。PC 与 App 同一套字体，中文、英文、数字都把 `PingFang SC` 写在 `font-family` 第一位。

| 顺序 | 字体 | 何时用 |
|------|------|--------|
| 1 | PingFang SC | 优先。macOS、iOS 的界面字体 |
| 2 | Hiragino Sans GB | 系统没有 PingFang SC 时的旧版 macOS 回退 |
| 3 | Noto Sans SC | Android、Linux 回退 |
| 4 | Microsoft YaHei | Windows 回退 |
| 5 | system-ui, sans-serif | 最后的系统界面字体 |

| 用途 | CSS | 规则 |
|------|-----|------|
| 界面文字 | `--font-sans` | 第一项必须是 PingFang SC |
| 资产、百分比、金额 | `--font-number` | 与 `--font-sans` 相同，第一项仍是 PingFang SC，并加 `font-variant-numeric: tabular-nums` |

不打包字体文件，使用系统里已安装的 PingFang SC。样张行首的 Ag 不是字体名。

CSS 变量：`type/{端}/{样式}` → `--type-{端}-{样式}`。端是 `pc` 或 `app`。例：`type/app/body-l-regular` → `--type-app-body-l-regular`。

## PC

| 样式 | Token | 用途 | 字号 | 行高 | 字重 |
|------|-------|------|-----:|------|------|
| Display | `type/pc/display` | 官网首屏主标题 | 48 | 1.5 | Regular |
| H1 Regular | `type/pc/h1-regular` | 页面主标题、专题标题 | 32 | 1.5 | Regular |
| H1 Medium | `type/pc/h1-medium` | 页面主标题、专题标题 | 32 | 1.5 | Medium |
| H1 Bold | `type/pc/h1-bold` | 页面主标题、专题标题 | 32 | 1.5 | Semibold |
| H2 Regular | `type/pc/h2-regular` | 一级模块标题 | 24 | 1.5 | Regular |
| H2 Medium | `type/pc/h2-medium` | 一级模块标题 | 24 | 1.5 | Medium |
| H2 Bold | `type/pc/h2-bold` | 一级模块标题 | 24 | 1.5 | Semibold |
| H3 Regular | `type/pc/h3-regular` | 卡片标题、模块标题 | 20 | 1.5 | Regular |
| H3 Medium | `type/pc/h3-medium` | 卡片标题、模块标题 | 20 | 1.5 | Medium |
| H3 Bold | `type/pc/h3-bold` | 卡片标题、模块标题 | 20 | 1.5 | Semibold |
| H4 Regular | `type/pc/h4-regular` | 次级标题、重点信息 | 18 | 1.5 | Regular |
| H4 Medium | `type/pc/h4-medium` | 次级标题、重点信息 | 18 | 1.5 | Medium |
| H4 Bold | `type/pc/h4-bold` | 次级标题、重点信息 | 18 | 1.5 | Semibold |
| Body L Regular | `type/pc/body-l-regular` | 官网正文、重要说明 | 16 | 1.5 | Regular |
| Body L Medium | `type/pc/body-l-medium` | 官网正文、重要说明 | 16 | 1.5 | Medium |
| Body L Bold | `type/pc/body-l-bold` | 官网正文、重要说明 | 16 | 1.5 | Semibold |
| Body M Regular | `type/pc/body-m-regular` | 后台正文、表格、常规列表 | 14 | 1.8 | Regular |
| Body M Medium | `type/pc/body-m-medium` | 后台正文、表格、常规列表 | 14 | 1.8 | Medium |
| Body M Bold | `type/pc/body-m-bold` | 后台正文、表格、常规列表 | 14 | 1.8 | Semibold |
| Body S Regular | `type/pc/body-s-regular` | 辅助信息、次要描述 | 13 | 1.5 | Regular |
| Body S Medium | `type/pc/body-s-medium` | 辅助信息、次要描述 | 13 | 1.5 | Medium |
| Body S Bold | `type/pc/body-s-bold` | 辅助信息、次要描述 | 13 | 1.5 | Semibold |
| Caption Regular | `type/pc/caption-regular` | 时间、说明、辅助标签 | 12 | 1.5 | Regular |
| Caption Medium | `type/pc/caption-medium` | 时间、说明、辅助标签 | 12 | 1.5 | Medium |
| Caption Bold | `type/pc/caption-bold` | 时间、说明、辅助标签 | 12 | 1.5 | Semibold |

## App

移动端 App 使用自己的字号，不套用 PC。

| 样式 | Token | 用途 | 字号 | 行高 | 字重 |
|------|-------|------|-----:|------|------|
| Huge | `type/app/huge` | 资产、页面大标 | 32 | 1.2 | Regular |
| Large number | `type/app/large-number` | 资产、百分比 | 26 | 1.3 | Regular |
| Head Title | `type/app/head-title` | 页面头部标题 | 24 | 1.3 | Regular |
| H1 | `type/app/h1` | 页面主标题 | 19 | 1.4 | Regular |
| H2 Regular | `type/app/h2-regular` | 卡片标题、模块标题 | 18 | 25px | Regular |
| H2 Medium | `type/app/h2-medium` | 卡片标题、模块标题 | 18 | 25px | Medium |
| H2 Bold | `type/app/h2-bold` | 卡片标题、模块标题 | 18 | 25px | Bold |
| Body L Regular | `type/app/body-l-regular` | 重要正文、输入内容，单行 | 16 | 1.5 | Regular |
| Body L 段落 | `type/app/body-l-paragraph` | 重要正文，多行 | 16 | 1.5 | Regular |
| Body L Medium | `type/app/body-l-medium` | 重要正文、输入内容 | 16 | 1.5 | Medium |
| Body L Bold | `type/app/body-l-bold` | 重要正文、输入内容 | 16 | 1.5 | Bold |
| Body M Regular | `type/app/body-m-regular` | 常规正文、列表描述，单行 | 15 | 1.5 | Regular |
| Body M 段落 | `type/app/body-m-paragraph` | 常规正文，多行 | 15 | 1.5 | Regular |
| Body M Medium | `type/app/body-m-medium` | 常规正文、列表描述 | 15 | 1.5 | Medium |
| Body M Bold | `type/app/body-m-bold` | 常规正文、列表描述 | 15 | 1.5 | Bold |
| Body S Regular | `type/app/body-s-regular` | 辅助说明 | 14 | 1.6 | Regular |
| Body S Medium | `type/app/body-s-medium` | 辅助说明 | 14 | 1.6 | Medium |
| Body S Bold | `type/app/body-s-bold` | 辅助说明 | 14 | 1.6 | Bold |
| Body SS Regular | `type/app/body-ss-regular` | 辅助说明 | 13 | 1.6 | Regular |
| Body SS Medium | `type/app/body-ss-medium` | 辅助说明 | 13 | 1.6 | Medium |
| Body SS Bold | `type/app/body-ss-bold` | 辅助说明 | 13 | 1.6 | Bold |
| Caption Regular | `type/app/caption-regular` | 时间、标签、次要信息 | 12 | 1.7 | Regular |
| Caption Medium | `type/app/caption-medium` | 时间、标签、次要信息 | 12 | 1.7 | Medium |
| Caption Bold | `type/app/caption-bold` | 时间、标签、次要信息 | 12 | 1.7 | Bold |
| Caption 导航 | `type/app/caption-nav` | 底部导航信息 | 11 | 1.7 | Regular |

## 用法

1. 先定端，再选样式。PC 页面只用 `type/pc/*`，App 只用 `type/app/*`。两端同名样式的字号可以不同。
2. App 的段落与同级 Regular 字号、行高相同，只用于多行。PC 没有段落 token。
3. App 底部导航只用 `caption-nav`。PC 没有这一档。
4. PC 可读文字最小 12px，App 最小 11px。不新增更小字号。
5. 旧色阶（40px 展示、17px 正文、PC 套用 App 的 19px 主标题等）不用于本规范。
6. 每个文本样式都写 `font-family: var(--font-sans)`。金额和百分比写 `var(--font-number)`。两项的第一字体都是 PingFang SC。

```css
:root {
  --font-sans: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", system-ui, sans-serif;
  --font-number: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", system-ui, sans-serif;
  font-synthesis: none;
  --type-pc-display-size: 48px;
  --type-pc-display-line: 1.5;
  --type-pc-h1-medium-size: 32px;
  --type-pc-h1-medium-line: 1.5;
  --type-pc-h1-medium-weight: 500;
  --type-pc-body-m-regular-size: 14px;
  --type-pc-body-m-regular-line: 1.8;
  --type-app-huge-size: 32px;
  --type-app-huge-line: 1.2;
  --type-app-h2-medium-size: 18px;
  --type-app-h2-medium-line: 25px;
  --type-app-caption-nav-size: 11px;
  --type-app-caption-nav-line: 1.7;
}
```
