# App 导航与轻反馈（L0）

视觉数值以 [`tokens.yaml`](tokens.yaml) 为准。挽留弹窗不走本节，走 [`sell-popup.md`](sell-popup.md)。

## Top bar（`nav-bar`）

视觉真源：[Figma 顶部导航-常规](https://www.figma.com/design/jflpIzZBUNd9HbH70guNFV/%F0%9F%8C%9FQieman-Design-Mobile?node-id=22287-143116) · 完整案例 [`nav-bar.md`](nav-bar.md)。

高度 **44px**（不含系统状态栏），左右 16px，**无底部分割线**。三栏等分：`[返回] [标题居中 17 Medium] [右侧操作]`。

- 一级页无返回；常规二级页有返回。右侧最多 2 个 24px 图标，或 15px `#999` 文字。
- 小程序 / 小顾 / 客服 / 顾问右侧用胶囊（更多 | 关闭）。搜索页用胶囊输入 +「取消」。
- 标题短；一页只有一条顶栏。高风险流程必须能返回或取消。

## Tab（页内分段，`tab-item`）

同一维度 2–5 项，如「持有中 / 交易中 / 历史」。不要把操作按钮放进 Tab。

| 状态 | 字色 | 指示 |
|------|------|------|
| 未选 | `{colors.text-secondary}` · `{typography.body-sm}` | 无指示或 1px 透明 |
| 选中 | `{colors.brand-primary}` · 600 | 底部 2px `{colors.brand-primary}` |
| 热区 | 高度 ≥ 44px | 可横滑，勿挤成 < 4 字宽点不中 |

切换后内容必须立刻换成当前 Tab，不要只改颜色。

## Tab bar（底栏，`tab-bar`）

一级入口 **3–5 项**。高度 **56px + safe-area**。白底、顶部分割线、`{shadow.floating}` 可省略（优先 hairline）。

| 元素 | Token |
|------|------|
| 图标 | 24px；未选 `-line` + `{colors.text-tertiary}`；选中 `-fill` + `{colors.brand-primary}` |
| 文案 | `{typography.caption-sm}` 12px |
| 热区 | 每项 flex:1，高度含安全区 |

且慢常见四项：首页 / 资产 / 圈子 / 我的（图标见 [`icons.md`](icons.md)）。二级页 **不要重复底栏**。

内容区底部预留 `56px + safe-area`，避免被挡住。协议、风险披露不要藏在底栏下面。

## Toast（`toast`）

视觉真源：[Figma 轻提示](https://www.figma.com/design/jflpIzZBUNd9HbH70guNFV/%F0%9F%8C%9FQieman-Design-Mobile?node-id=474-10887) · 完整案例 [`toast.md`](toast.md)。

短反馈，白底 HUD **居中**，不要深色贴底条。成功 / 失败 / 默认 **1.5–2s** 消失；加载 / 进行中等到有结果。

- `{components.toast}`：白卡、8px 圆角、`{shadow.toast-heavy}`、15 Regular `{colors.text-secondary}`。
- 状态：成功（主色勾）/ 失败（错误叉）/ 异常（警告）/ 进行中 / 加载 / 默认纯文字。
- `role="status"`；不要用 Toast 承载风险、费用、协议、交易确认。

## Sticky action（吸底主操作）

表单提交用。一条主按钮，协议勾选在按钮上方。底 padding 含 `safe-area-inset-bottom`。风险提示必须在吸底栏 **之上** 仍可见。
