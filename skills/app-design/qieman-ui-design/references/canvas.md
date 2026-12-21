# 画布尺寸（App / PC）

生成前先定端，再复制对应壳。**禁止把 375 稿等比放大到 1440 / 1920**；PC 重新排版（多列、顶栏、无底栏）。

## 选用

| 端 | 画布 | 何时 | 复制 |
|----|------|------|------|
| App | **375 × 812px** | 手机、App、移动端、未指定端 | [`../assets/templates/app-shell.html`](../assets/templates/app-shell.html) |
| PC | **1440 × 900px** | 桌面、PC、工作台、看板；PC 默认 | [`../assets/templates/pc-shell.html`](../assets/templates/pc-shell.html) |
| PC 大屏 | **1920 × 1080px** | 用户说大屏 / 1080p / FHD / 全高清 / 演示屏 | 同一 `pc-shell.html`，给 `.canvas` 加 `is-fhd` |

未指定端 → App 375×812。未指定 PC 档 → 1440×900，不要用 1920。

Token：`{canvas.app}` `{canvas.pc}` `{canvas.pc-wide}`。CSS：`--canvas-w` / `--canvas-h`。

## App · 375 × 812

- 宽锁 375；高至少 812。内容更长时 **加高画布**，不要横向溢出或缩到 375 以下。
- 左右 `{spacing.h5-safe}` 16px。主按钮 49px 胶囊；输入 / 热区 ≥ 44px。
- 标准 App 页带底栏 56px + safe-area；二级页去掉底栏。
- Toast 相对 375 画布居中，见 [`toast.md`](toast.md)。

## PC · 1440 × 900（默认）

- 画布固定 1440×900。内容超出高度时 **画布内滚动**，不要改成别的宽高。
- 左右 `{spacing.pc-safe}` 32px。顶栏 64px，不要 App 底栏。
- 指标默认 4 列；主区可 8+4 / 7+5 分栏。主按钮可 Hug，不必拉满宽。
- 可用 hover；可点热区仍 ≥ 40px。

## PC 大屏 · 1920 × 1080

- 只在用户明确要大屏时用。`.canvas.is-fhd`：`--canvas-w: 1920px; --canvas-h: 1080px`。
- 内容区最大宽 `{canvas.pc-wide.contentMax}` **1440px 居中**；外侧留白，不要把卡片拉到 1920 通栏。
- 左右 `{spacing.pc-safe-wide}` 48px。字号 / 组件仍走本层 token，不要为了填屏放大字。

## 硬约束

- 只使用上表三档。不要 390、430、1280、1366 等临时尺寸，除非用户写明。
- App 与 PC 可以同一业务做两份稿，但是两套布局，不是一份 CSS `transform: scale`。
- 运营活动弹窗 / 抽奖领券仍不在本层；PC 产品页、投顾看板、账户复盘桌面版用本规范。
