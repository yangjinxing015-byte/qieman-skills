# 色彩用法

先读 [color-tokens.md](color-tokens.md) 取色值。本文只规定怎么配对。

目录：角色 · 配方 · 对比度 · 图表 · 写进代码

## 角色

| 角色 | Token 组 | 用在 |
|------|----------|------|
| 阅读层次 | foreground/neutral → subtlest | 标题、正文、说明、辅助、占位 |
| 品牌 | primary / primary faded | 链接、选中、主按钮、品牌浅底 |
| 点缀 | accent / accent faded | 活动标签。小面积 |
| 状态 | success / error / warning | 完成、失败、提醒 |
| 涨跌 | rise / fall | 收益方向。页面用 foreground，色块用 onbackground |
| 表面 | background/page、background/card | 页面和卡片分层 |
| 结构线 | border/default、border/neutral faded | 分割。聚焦改 border/primary |
| 色块上的字 | onbackground | 实色按钮和色块 |
| 数据系列 | chart/01–12 | 只进图表 |

面积：大面积用页面灰和白卡片。深蓝做识别。橙色一个视口一两处。红绿只表示方向和状态。

浅色页面若 `page/default` 和 `card/default` 都是白，用 `background/page/deep` 做页面底，或给卡片加 `border/default`。深色里卡片本身比页面亮。

## 配方

| 场景 | 背景 | 文字 | 边框 |
|------|------|------|------|
| 主按钮 | background/primary | onbackground/inverse | 无 |
| 次按钮 | background/primary faded | foreground/primary | border/primary |
| 文字按钮 / 链接 | 透明 | foreground/primary | 无 |
| 辅助标签 | background/accent faded | foreground/neutral | 无 |
| 成功提示 | background/success faded | foreground/neutral | border/success faded |
| 错误提示 | background/error faded | foreground/error | border/error |
| 提醒 | background/warning faded | foreground/neutral | border/warning faded |
| 禁用 | background/neutral disabled | foreground/neutral subtler | 无 |
| 页面涨跌 | 透明 | foreground/rise 或 fall | 无 |
| 色块涨跌 | 有色填充 | onbackground/rise 或 fall | 无 |
| 输入框 | background/card/default | foreground/neutral | border/default |
| 卡片内分割 | 无 | 无 | border/default |
| 页面分割 | 无 | 无 | border/neutral faded |
| 弹层蒙层 | unusual/mask | — | 无 |

补充：

- 主按钮一个视口一个。深色文案保持简短，字号 16px 起。
- 次按钮描边用 `border/primary`，不用 `border/primary faded`。
- 链接除了颜色，还要有下划线或明确的位置。
- 成功、提醒的图标用对应状态色，句子用 `foreground/neutral`。
- 输入占位用 `foreground/neutral subtlest`。聚焦改 `border/primary`。错误同时改 `border/error`。
- 禁用要写出不可用的原因或状态，不只靠变灰。
- 持平数字用 `foreground/neutral`。

## 对比度

正文线 4.5:1。大号文字和控件线 3:1。达不到的颜色缩小它承担的阅读任务，不从色板里删掉。

| 组合 | 对比度 | 怎么用 |
|------|--------|--------|
| foreground/neutral #333333 / 白 | 12.63:1 | 正文 |
| foreground/neutral subtle #606060 / 白 | 6.29:1 | 副文本 |
| foreground/neutral subtler #999999 / 白 | 2.85:1 | 只做辅助 |
| foreground/neutral subtlest #CCCCCC / 白 | 1.61:1 | 只做占位和水印 |
| 白字 / background/primary #062574 | 13.77:1 | 主按钮 |
| 白字 / #FF6924、#07AD8F、#EA9500 | 2.88 / 2.84 / 2.39 | 实心橙、绿、黄不放长文 |
| foreground/error #F5222D / 白 | 4.08:1 | 短标签、大数字 |
| 深色正文 #F0F0F0 / page default | 16.56:1 | 深色正文 |
| 深色主色字 #A6BCF2 / 深色页面 | 9.97:1 | 深色链接 |
| #F0F0F0 / 深色主按钮 #4C73D6 | 3.90:1 | 按钮文案保持简短 |
| border/default #E6E6E6 / 白 | 1.25:1 | 结构线，不代替文字 |

浅色模式下，accent、success、warning 做图标和浅底，句子用 neutral。

## 图表

1. 分类系列从 `chart/01` 开始，按数据项顺序取到 `chart/12`。
2. 同一张图不重复、不跳号。
3. `chart/13` 给中性、其他、未分类。
4. `chart/cash` 给现金、货币类浅色块。`chart/wallet` 给钱包，不进 01–12。
5. 深色 02 与 08 都是 #CF1322，07 与 12 都是 #002D9E。这两对同时出现时加系列名称。
6. 不拿图表色做按钮或正文，不拿 rise / fall 做系列色。

## 写进代码

```css
:root {
  --color-foreground-neutral: #333333;
  --color-foreground-primary: #062574;
  --color-background-primary: #062574;
  --color-onbackground-inverse: #FFFFFF;
}

[data-theme="dark"] {
  --color-foreground-neutral: #F0F0F0;
  --color-foreground-primary: #A6BCF2;
  --color-background-primary: #4C73D6;
  --color-onbackground-inverse: #F0F0F0;
}
```

其余 token 按同一规则从 [color-tokens.md](color-tokens.md) 展开。组件里写 `var(--color-...)`，不写裸色值。

## 交付前核对

- 每个颜色都有 token 名
- 浅色和深色用同一组名字
- 涨跌和成功、错误没有互借
- 主按钮文字是 onbackground/inverse
- 橙色没有铺成大面积正文
- 图表序号连续，命名角色没有插进 01–12
