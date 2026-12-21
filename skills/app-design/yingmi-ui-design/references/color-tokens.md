# 色彩 Token

来源：盈米 UI 设计规范色彩变量。同一 token 名覆盖 Light 与 Dark。

目录：前景 · 背景 · 边界 · 固定色 · 特殊 · 图表 · 命名差异

CSS 变量：把 token 路径里的 `/` 和空格换成 `-`，加上 `--color-`。例：`foreground/neutral subtle` → `--color-foreground-neutral-subtle`。

## 命名差异

按变量名调用，不按色卡上的笔误。

| 色卡写法 | 变量名 | 说明 |
|----------|--------|------|
| chart/neutral | `chart/13` | 中性、其他、未分类 |
| background/card/deepest（第二张） | `background/card/chat blue` | 聊天气泡。前一张才是真正的 `card/deepest` |
| background/accent、border/accent | 与 `foreground/accent` 同值 | 色板绑在 foreground/accent 上，没有独立色值 |
| mistery | `background/mistery` | 拼写保持 mistery |

## 前景色 foreground

文字、图标，以及画在表面之上的颜色。

| Token | Light | Dark | 用途 |
|-------|-------|------|------|
| foreground/neutral | #333333 | #F0F0F0 | 标题、正文、图标、按钮默认文字 |
| foreground/neutral subtle | #606060 | #E6E6E6 | 副文本、说明 |
| foreground/neutral subtler | #999999 | #999999 | 辅助信息。浅色白底对比度不足，不放关键句 |
| foreground/neutral subtlest | #CCCCCC | #7A7A7A | 备注、占位。浅色不单独成句 |
| foreground/inverse | #FFFFFF | #2C2C2E | 反色文字。浅色为白；深色用在仍保持浅色的表面上 |
| foreground/rise | #F5222D | #FF4D4F | 上涨、正收益 |
| foreground/fall | #07AD8F | #3DB8A2 | 下跌、负收益 |
| foreground/primary | #062574 | #A6BCF2 | 品牌主色文字、链接、选中 |
| foreground/primary faded | #F5F8FF | #000E33 | 品牌浅底 |
| foreground/accent | #FF6924 | #FF6924 | 品牌辅助，小面积 |
| foreground/accent faded | #FFF1EB | #381200 | 辅助色浅底 |
| foreground/success | #07AD8F | #3DB8A2 | 成功、完成 |
| foreground/success faded | #E6F7F4 | #01231D | 成功浅底 |
| foreground/error | #F5222D | #FF4D4F | 错误、失败、风险 |
| foreground/error faded | #FFF1F0 | #5C0011 | 错误浅底 |
| foreground/warning | #EA9500 | #FFB92E | 提醒、待处理 |
| foreground/warning faded | #FFFAEF | #2E1D00 | 提醒浅底 |
| foreground/special 1 | #767AD8 | #9195E0 | 与品牌蓝、涨跌色分开的紫色文字 |

深色文字主色 `#A6BCF2` 和深色按钮填充 `#4C73D6` 不是同一个值。

## 背景色 background

### 页面

| Token | Light | Dark | 用途 |
|-------|-------|------|------|
| background/page/white | #FFFFFF | #000000 | 纯白画布。深色为纯黑 |
| background/page/default | #FFFFFF | #111112 | 默认页面。深色不是纯黑 |
| background/page/deep | #F9FAFB | #111112 | 浅灰页面，托起白卡片 |
| background/page/deeper | #F7F7F7 | #111112 | 更深的页面底 |
| background/page/deeper 2 | #F7F7F7 | #2C2C2E | 浅色与 deeper 相同。深色做第二层页面底 |
| background/page/deepest | #F0F0F0 | #111112 | 浅色里最明确的灰页面 |

### 卡片

浅色里 `deepest` 比 `deeper2` 更浅。按名字取，不当成从浅到深的阶梯。

| Token | Light | Dark | 用途 |
|-------|-------|------|------|
| background/card/default | #FFFFFF | #2C2C2E | 主卡片。深色比页面更亮 |
| background/card/deep | #F9FAFB | #3D3D3D | 卡片内第一层分组 |
| background/card/deeper | #F7F7F7 | #3D3D3D | 卡片内第二层分组 |
| background/card/deeper2 | #E8E8E8 | #454545 | 卡片里更明确的灰块 |
| background/card/deepest | #F0F0F0 | #333333 | 表头、分段底 |
| background/card/chat blue | #E2EAFF | #001447 | 聊天或品牌向信息气泡 |
| background/card/system | #D4D9DF | #111112 | 系统消息、弱提示条 |

### 通用

| Token | Light | Dark | 用途 |
|-------|-------|------|------|
| background/neutral | #999999 | #7A7A7A | 中性色块、图标底。不铺满页面 |
| background/neutral faded | #E6E6E6 | #3D3D3D | 未选中、轨道、弱填充 |
| background/neutral disabled | #F0F0F0 | #333333 | 禁用控件底 |
| background/white | #FFFFFF | #3D3D3D | 名为白的表面。深色不是纯白 |
| background/primary | #062574 | #4C73D6 | 主按钮、主色填充 |
| background/primary faded | #F5F8FF | #000E33 | 次按钮、品牌浅底、选中底 |
| background/accent | #FF6924 | #FF6924 | 辅助色填充。同 foreground/accent |
| background/accent faded | #FFF1EB | #381200 | 辅助色浅底。同 foreground/accent faded |
| background/success | #07AD8F | #07AD8F | 成功填充。深色文字成功色是 #3DB8A2 |
| background/success faded | #E6F7F4 | #01231D | 成功提示底 |
| background/error | #F5222D | #FF4D4F | 错误填充 |
| background/error faded | #FFF1F0 | #5C0011 | 错误提示底 |
| background/warning | #EA9500 | #FFB92E | 提醒填充 |
| background/warning faded | #FFFAEF | #2E1D00 | 提醒底 |
| background/mistery | #767AD8 | #9195E0 | 紫色特殊底 |
| background/mistery faded | #F1F2FB | #18182B | 紫色浅底 |

## 边界色 border

浅色描边负责结构，不负责阅读对比。聚焦和选中用 `border/primary`。

| Token | Light | Dark | 用途 |
|-------|-------|------|------|
| border/default | #E6E6E6 | #606060 | 卡片内分割、输入框默认描边 |
| border/neutral faded | #D8D8D8 | #3D3D3D | 页面级分割 |
| border/neutral | #999999 | #CCCCCC | 需要被看见的中性边界 |
| border/primary | #062574 | #4C73D6 | 聚焦、选中、品牌描边 |
| border/primary faded | #F5F8FF | #000E33 | 极弱品牌描边。白底上几乎看不见，只铺在品牌浅底上 |
| border/accent | #FF6924 | #FF6924 | 辅助色描边。同 foreground/accent |
| border/accent faded | #FFF1EB | #381200 | 辅助色浅描边 |
| border/success | #07AD8F | #3DB8A2 | 成功描边 |
| border/success faded | #CDEFE9 | #034539 | 成功浅描边 |
| border/error | #F5222D | #FF4D4F | 错误描边 |
| border/error faded | #FFCCC7 | #820014 | 错误浅描边 |
| border/warning | #EA9500 | #FFB92E | 提醒描边 |
| border/warning faded | #FFF0D6 | #613E00 | 提醒浅描边 |
| border/special 1 | #767AD8 | #9195E0 | 紫色描边 |
| border/special 2 | #074885 | #6B9CCA | 另一支蓝，用来和品牌主色区分 |

## 固定色 onbackground

画在有色背景上的文字和图标。页面正文不用这一组。

| Token | Light | Dark | 两种模式 |
|-------|-------|------|----------|
| onbackground/default | #333333 | #333333 | 相同 |
| onbackground/subtle | #606060 | #606060 | 相同 |
| onbackground/subtler | #999999 | #7A7A7A | 深色不同 |
| onbackground/inverse | #FFFFFF | #F0F0F0 | 实色按钮文字 |
| onbackground/primary | #062574 | #4C73D6 | 深色不同 |
| onbackground/accent | #FF6924 | #FF5000 | 深色与 foreground/accent 不同 |
| onbackground/rise | #F5222D | #F5222D | 相同。页面涨跌改用 foreground/rise |
| onbackground/fall | #07AD8F | #07AD8F | 相同。深色页面跌幅改用 foreground/fall |

## 特殊色 unusual

常规页面、按钮、正文不进这一组。

| Token | Light | Dark | 用途 |
|-------|-------|------|------|
| unusual/mask | rgba(0, 0, 0, 0.60) | rgba(0, 0, 0, 0.80) | 弹层蒙层 |
| unusual/inverse | rgba(255, 255, 255, 0.60) | rgba(0, 0, 0, 0.60) | 需要透出底层的覆盖 |
| unusual/primary | #062574 | #F0F0F0 | 特殊导航、运营位。深色不是普通主按钮 |
| unusual/primary faded | #F0F6FF | #9CCBF8 | 特殊运营浅底。深色与 background/primary faded 不同 |

## 图表色 chart

`chart/01`–`chart/12` 按数据项顺序取用。命名角色不插入序号。

| Token | Light | Dark | 用途 |
|-------|-------|------|------|
| chart/13 | #BBC4CE | #94A1AD | 色卡写 chart/neutral。中性、其他、未分类 |
| chart/cash | #DBEBFF | #69B1F4 | 现金、货币类浅色块 |
| chart/wallet | #EA9500 | #EA9500 | 钱包。两种模式相同 |
| chart/01 | #4C73D6 | #4C73D6 | 系列 1 |
| chart/02 | #FF7875 | #CF1322 | 系列 2。深色与 chart/08 同值 |
| chart/03 | #FBCA74 | #C77F00 | 系列 3 |
| chart/04 | #7DD4C4 | #068A72 | 系列 4 |
| chart/05 | #ADAFE8 | #5E62AD | 系列 5 |
| chart/06 | #68E0F3 | #0D94AA | 系列 6 |
| chart/07 | #A6BCF2 | #002D9E | 系列 7。深色与 chart/12 同值 |
| chart/08 | #FFA39E | #CF1322 | 系列 8。深色与 chart/02 同值 |
| chart/09 | #EDC273 | #AB853F | 系列 9 |
| chart/10 | #9CCBF8 | #166DBE | 系列 10 |
| chart/11 | #C8CAEF | #474982 | 系列 11 |
| chart/12 | #002D9E | #002D9E | 系列 12 |

深色里 02 与 08、07 与 12 会同时出现时，给系列加上名称，不只靠颜色区分。资产类别和序号的对应不在本表里，沿用变量色使用说明，不在这里新编映射。
