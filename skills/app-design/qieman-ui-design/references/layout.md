# 布局、层级、响应式

## Spacing

4px 基准。常用：8 / 12 / 16 / 24 / 32 / 48 / 64px（`{spacing.*}`）。

- 页面左右安全边距：移动端 `{spacing.h5-safe}` 16px。
- 卡片内边距：标准 16px；信息密集 12px；大模块 24px。
- 模块间距：默认 16px；大区块 32–64px。
- 图表：标题与图 ≥ 12px；图与说明 ≥ 8px。

## Containers

- **App 画布：375 × 812px**（宽锁 375，高至少 812）。左右 `{spacing.h5-safe}` 16px。
- **PC 画布：1440 × 900px**（默认）。左右 `{spacing.pc-safe}` 32px。内容超出则画布内滚动。
- **PC 大屏：1920 × 1080px**（用户明确要求时）。内容最大宽 1440 居中，左右 `{spacing.pc-safe-wide}` 48px。
- 细则与选壳 → [`canvas.md`](canvas.md)。不要把 App 稿等比放大到 PC。
- 报告页最大宽 960–1120px（报告 skill 再收紧）。
- 长图：顶部和底部留呼吸，避免首屏堆满。

## Elevation

层级优先用背景、边框、间距、字号；不要厚重投影、玻璃拟态、霓虹、3D。

| Level | Token | 用途 |
|---|---|---|
| Flat | `{shadow.none}` | 页底、页头海报、页尾 |
| Hairline | 1px `{colors.border-default}` | 表格、输入框、白底上的嵌套块 |
| Soft Card | `{shadow.card-soft}` | 灰底上的白卡：无描边，靠白底 + 轻阴影浮起 |
| Floating | `{shadow.floating}` | 底栏、浮层、轻量弹窗 |
| Toast HUD | `{shadow.toast-heavy}` | 仅居中轻提示，见 [`toast.md`](toast.md) |

## Radius

同一页只用 2–3 个圆角层级。

| Token | 值 | 用途 |
|---|---:|---|
| `{rounded.none}` | 0 | 页尾、满版底 |
| `{rounded.xs}` | 4px | 表内小标签；按钮 `rounded=off` / 双行按钮 |
| `{rounded.sm}` | 8px | 输入框、小卡 |
| `{rounded.md}` | 12px | 标准卡、摘要卡 |
| `{rounded.lg}` | 20px | 图表卡、策略卡 |
| `{rounded.xl}` | 24px | 大型模块、手机外壳圆角除外 |
| `{rounded.pill}` | 9999px | App 默认按钮（Figma `rounded=on`）、胶囊标签 |
| `{rounded.full}` | 9999px | 正圆图标按钮、头像 |

## Breakpoints

画布按 [`canvas.md`](canvas.md) 三档出稿，不按下面的区间临时改设计稿尺寸。下列仅用于「同一套 HTML 要自适应」时的折行。

| Name | 宽度 | 行为 |
|---|---:|---|
| App 画布 | 375px | 单列；指标 2 列；16px 边距 |
| Phone | 376–640px | 仍按 App 组件节奏 |
| Tablet | 641–1023px | 过渡；不要当正式画布 |
| PC 画布 | 1440px | 指标 4 列；顶栏；无底栏 |
| PC 大屏 | 1920px | 内容 1440 居中 |

折叠：指标 4→3→2→1；图表移动端单列；表格移动端横滑或卡片化。PC 不要用 App 底栏。

## Touch

- App：主按钮视觉高度 49px；输入框最小高度 44px；small/medium 按钮热区 ≥ 44px。
- PC：主按钮可 Hug（高 40px）；可点热区 ≥ 40px；可用 hover，不要只靠 hover 才能完成主操作。
- 图标按钮热区 40–44px。
- 筛选标签点击高度 ≥ 32px。
