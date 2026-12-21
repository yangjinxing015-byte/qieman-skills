# App 顶部导航条

设计稿：[Qieman Design Mobile · 顶部导航-常规](https://www.figma.com/design/jflpIzZBUNd9HbH70guNFV/%F0%9F%8C%9FQieman-Design-Mobile?node-id=22287-143116)（`22287:143116`）。母版 `母版/导航`。

落地数值以本文件 + [`tokens.yaml`](tokens.yaml) `{components.nav-bar}` 为准。页内分段、底栏仍见 [`navigation.md`](navigation.md)。

**不要画底部分割线。** 稿面是状态栏 + 44px 导航条，无描边、无阴影。

## 结构

```text
状态栏 44px（系统，不重绘）
导航条 44px · 宽 375 · 左右 padding 16
  [左 flex:1]  [标题 flex:1 居中]  [右 flex:1 右对齐]
```

| 项 | 值 | Token |
|----|-----|--------|
| 导航条高 | 44px | `{components.nav-bar.minHeight}` |
| 水平 padding | 16px | `{spacing.h5-safe}` |
| 标题 | PingFang Medium 17 / 25 · `#333333` · 居中 | `{typography.title-sm}` · `{colors.text-primary}` |
| 返回 | 24px `ri-arrow-left-s-line` | `{icons.sizes.lg}` |
| 右侧图标 | 24px，间距 24px，最多 2 个 | `{icons.sizes.lg}` |
| 右侧文字 | Regular 15 / 1.5 · `#999999` | `{typography.body-sm}` · `{colors.text-tertiary}` |
| 小标题 | Regular 11 / 1.7 · `#999999`，紧贴标题下 | `{typography.micro-legal}` |
| 底 / 边 | 透明或页底色，**无** 1px 底边 | 无 |

三栏各 `flex: 1`，标题才真正居中。左栏只放返回时，右栏空也要占位，不要把标题挤到左边。

## 属性

| 属性 | 取值 |
|------|------|
| 模式 | `light`（默认）· `dark` |
| 类型 | `一级页` · `常规` · `小程序` · `tab` · `搜索` · `小顾` · `客服` · `顾问` |
| 文本 | `off` / `on`：右侧文字 |
| icon | `0` / `1` / `2`：右侧图标个数 |
| 小标题 | `off` / `on`：标题下辅文 |

App 标准页默认 **light + 常规**。`dark` 只用于海报 / 深底，标题改 `#F0F0F0`，图标同步反白。375 浅色页不要默认深色顶栏。

## 类型

| 类型 | 何时 | 左 | 中 | 右 |
|------|------|----|----|-----|
| 一级页 | Tab 根页 | 无返回 | 页标题 | 空 |
| 常规 | 二级页 | 返回 | 页标题 | 文字或 0–2 图标 |
| 小程序 | 内嵌小程序 | 返回 + 首页（间距 10px，组宽 80px） | 页标题 | 胶囊：`···` \| 关闭，16px 图标，0.5px `#999` 边，胶囊圆角 |
| tab | 顶栏内切页 | 返回 | 2 个 Tab，间距 24px | 与左对称的 24px 图标 |
| 搜索 | 搜索页 | — | 胶囊输入（高随 44 条，左右 16，圆角 pill，0.5px `{colors.border-default}`） | 「取消」15 Regular `#333`，距输入 16px |
| 小顾 / 客服 / 顾问 | 对话页 | 返回 + 首页 | 头像叠在条中线，直径 52px，下沿探出导航条 | 小程序同款胶囊 |

头像用正式资源，不重绘。小顾用 AI 小顾图形（见 [`logos.md`](logos.md)）；客服 / 顾问用对应头像。

## Tab（顶栏内）

选中：17 Medium `{colors.brand-primary}`，下方指示条 **3 × 22px**，圆角 1.5px，同色。

未选：17 Medium `{colors.text-secondary}` `#606060`，无指示条。

切换后内容立刻换，不要只改颜色。页内内容区 Tab 仍用 [`navigation.md`](navigation.md) 的 `tab-item`，不要和顶栏 Tab 叠两套。

## 搜索条

```text
[ 🔍 关键词 |  × ]  取消
```

- 搜索图标 20px，输入字 15 Regular `{colors.text-primary}`。
- 光标色 `{colors.brand-primary}`。
- 清除用 20px `ri-close-circle-fill`，`{colors.text-tertiary}`。
- 「取消」退出搜索，不要做成主按钮。

## 硬约束

- 一页一条顶栏。高风险流程必须能返回或取消。
- 标题短，优先 1 行。有小标题时总高度仍是 44px，不要把导航条撑高。
- 右侧文字是弱操作，不要用主色、不要当唯一主 CTA。
- 图标 Remix `-line`，热区 ≥ 40px。
- 状态栏交给系统，HTML 原型可不画时间 / 信号。

## HTML 落地（常规二级页）

```html
<header class="nav">
  <button class="nav-back" type="button" aria-label="返回">
    <i class="ri-arrow-left-s-line" aria-hidden="true"></i>
  </button>
  <h1 class="nav-title">页标题</h1>
  <span class="nav-side"></span>
</header>
```

```css
.nav {
  display: flex;
  align-items: center;
  height: 44px;
  padding: 0 16px;
  background: transparent;
}
.nav-back,
.nav-side {
  flex: 1;
  display: flex;
  align-items: center;
  min-width: 0;
}
.nav-side { justify-content: flex-end; gap: 24px; }
.nav-back i { font-size: 24px; color: var(--text-primary); }
.nav-title {
  flex: 1;
  margin: 0;
  text-align: center;
  font-size: 17px;
  font-weight: 500;
  line-height: 25px;
  color: var(--text-primary);
}
```
