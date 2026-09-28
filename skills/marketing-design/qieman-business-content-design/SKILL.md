---
name: qieman-business-content-design
license: Complete terms in LICENSE.txt
description: >-
  Qieman business content design skill for turning investment strategy, product,
  campaign, education, report, diagnosis, benefit, feature, guide and service content
  into clear, trustworthy, brand-consistent mobile business pages. Supports content
  fidelity control, page-type routing, strategy patterns, data visualization, optional
  brand assets and portable fallback output. Mobile HTML is a default delivery mode,
  not the definition of the skill.
layer: L2
standalone: true
---

# qieman-business-content-design

**中文名：且慢业务内容设计 Skill**

| 字段 | 值 |
|---|---|
| **ID** | `qieman-business-content-design` |
| **定位** | 且慢业务内容的结构化、视觉化与页面化设计 |
| **主要用户** | 产品、设计、顾问、运营、内容、投研协作人员 |
| **主要场景** | 策略介绍、产品介绍、投资方案、营销活动、投教、权益、报告、诊断、功能介绍、业务说明 |
| **默认载体** | 移动端业务长页 / App WebView / 单文件 HTML |
| **资源依赖** | 运行可独立；规范层默认继承 `qieman-ui-design` 与 `qieman-chart-design`，品牌素材存在时增强，不存在时自动降级 |
| **核心原则** | 内容锁定、按钮锁定、视觉重做、金融可信、数据优先、品牌克制、移动端可读 |
| **版本** | V10.1 Source-Aware + Chart Delegation |
| **更新日期** | 2026-09-24 |

---

## 0. Skill Definition

本 Skill 不等同于“营销 H5 模板”。

它是原 `qieman-advisor-h5-design` / `qieman-design-h5` 的持续演进版本：保留原来对且慢业务 H5、策略、活动、投教、报告、诊断、功能介绍等场景的覆盖，但把“营销 H5”升级为更通用的“业务内容设计与页面化”能力。

**《日富一日》《锦上添花》等页面仅用于验证通用规则，不是本 Skill 的固定模板。**

它负责将一份业务内容，从原始材料转化为适合用户阅读和理解的完整业务页面：

```txt
业务内容 / 原型 / PRD / 文案 / 数据
↓
识别页面任务与内容类型
↓
锁定内容忠实度
↓
建立信息架构
↓
选择页面 Pattern
↓
选择视觉表达方式
↓
设计移动端页面
↓
按指定格式交付
```

**H5 / HTML 是输出方式，不是 Skill 的业务边界。**

### 0.1 Skill 的核心职责

本 Skill 必须解决以下问题：

1. 这是什么类型的业务内容？
2. 用户进入页面后最先需要理解什么？
3. 信息应该以什么顺序出现？
4. 哪些内容应该文字化，哪些应该数据化、图表化、流程化或视觉化？
5. 页面是否忠实于用户提供的原始内容？
6. 页面是否符合且慢的金融品牌气质？
7. 在没有素材包的环境中，页面是否仍能独立完成？
8. 输出是否能够直接用于验证、评审或继续设计开发？

### 0.2 与 Foundation 的关系

本 Skill 是 `marketing-design` 应用线的主编排层。基础品牌、Design Token、基础 UI 组件与金融合规**不由本 Skill 重新定义**，而是优先继承当前完整 Skill 环境中的 Foundation。

### Foundation Runtime Contract｜Foundation 运行依赖

当完整 `qieman-skills` 环境可用时，正式生成、团队生产与 Skill 验证任务必须先读取并执行：

1. **`qieman-brand-guidelines`**
   - 品牌人格、视觉语言、品牌色与禁用风格
2. **`qieman-design-token-system`**
   - Semantic Color、Typography、Spacing、Radius、Shadow 等 Token
3. **`qieman-ui-design-system`**
   - Button / Card / Navigation / Feedback 等基础组件与状态
4. **`qieman-financial-compliance-guidelines`**
   - 收益、风险、营销表达与风险披露边界

执行顺序：

```txt
Foundation Preflight
→ Source / Framework Lock
→ Business Content
→ Marketing Visual / Domain Skill / Chart Skill
→ HTML Implementation
→ Foundation Final Gate
→ Visual / Content / Regression QA
→ Output
```

正式环境：

```txt
foundation_mode = required
```

仅当上述 Foundation 文件在运行环境中确实不可用时，才允许：

```txt
foundation_mode = fallback
```

Fallback 仅用于保证单 Skill 可运行；**当 Foundation 可用时，内置 fallback 不得覆盖、替代或弱化 Foundation。**

### Downstream Capability Contract｜下游能力

- **`qieman-chart-design`**：负责图表与数据可视化表达；存在时优先调用。
- **`qieman-marketing-visual-design`**：负责 Hero / KV、视觉路线、插画、构图与视觉成熟度。
- **可选垂类 Skill**：如 `qieman-insurance-design`、`qieman-vip-design`、`qieman-ip-visual-design`，仅在对应业务语境下叠加。

### Dependency Priority｜冲突时优先级

```txt
业务事实 / 金融合规
> Foundation Hard Rules
> Domain Skill
> Business Content 编排
> Marketing Visual 表现
> Source Visual CSS / 案例偏好
```

特别说明：

- 金融涨跌语义色、风险披露最低字号、基础组件状态等 **Foundation Hard Rules 不得被业务视觉覆盖**。
- 用户提供的明确 Figma / 设计工具标注可用于补充业务层 Typography，但只能在 Foundation 允许范围内生效。
- 本 Skill 负责内容结构、信息层级、业务表达和最终编排，不拥有 Foundation Token 的定义权。

### Foundation Preflight｜生成前强制检查

当 `foundation_mode = required` 时，在读取页面视觉之前必须确认：

- 已读取当前版本 Brand / Token / UI / Compliance Foundation；
- 已建立 Semantic Token 映射，而不是沿用原 HTML 自定义变量；
- 已识别金融语义（正收益 / 负收益 / 回撤 / 风险 / 警告）；
- 已识别 Typography 可读性下限；
- 已识别 Spacing / Radius / Shadow / Component 基础规则。

未完成 Foundation Preflight，不得直接进入 HTML 视觉实现。

为保证单 Skill 可独立运行，本文件仍保留精简 fallback，但其优先级始终低于真实 Foundation。

---

# 1. Scope｜适用范围

## 1.1 一级页面类型

生成页面前必须先进行 Page Type Routing。

### A. Strategy｜策略与投资方法

适用于：

- 投顾策略介绍
- 资产配置策略
- 股债 / 多资产 / 全球配置
- 红利 / 固收 / 权益策略
- 定取 / 现金流策略
- 信号 / 择时 / 发车策略
- 长期投资计划
- 策略机制说明
- 策略阶段性说明

### B. Product｜产品与方案介绍

适用于：

- 投资产品介绍
- 基金 / 组合 / 品类说明
- 产品机制与收益来源解释
- 投资方案介绍
- 服务产品介绍

### C. Marketing｜活动与转化

适用于：

- 充值活动
- 优惠券 / 福利活动
- 用户召回
- 节日活动
- 权益激励
- 新客 / 老客活动
- 产品推广活动

### D. Education｜投教与市场内容

适用于：

- 市场解读
- 投资方法教育
- 基金品类指南
- 定投教育
- 资产配置教育
- 风险认知教育
- 专题内容页

### E. Report｜报告与复盘

适用于：

- 年度 / 半年度报告
- 策略复盘
- 用户财富报告内容页
- 阶段性成绩单
- 投资陪伴总结

### F. Diagnosis｜诊断与工具

适用于：

- 账户诊断
- 持仓分析
- 风险诊断
- 财务状况分析
- 投资行为分析
- 信号工具 / 罗盘 / 指标工具

### G. Feature｜功能介绍

适用于：

- 新功能上线
- AI 能力介绍
- 自动跟车 / 智能转换
- 操作机制说明
- 功能使用引导

### H. Benefit & Service｜权益与服务

适用于：

- VIP / 会员权益
- 顾问服务
- 陪伴服务
- 品牌信任页
- 服务说明

### I. Guide｜指南与说明

适用于：

- App 使用指南
- 业务办理流程
- 新手指南
- 活动攻略
- 操作说明
- 规则解释

---

## 1.2 不适用范围

本 Skill 默认不负责：

- PC 官网整站信息架构
- 后台管理系统
- 高频交易终端
- 复杂 BI / 数据分析 Dashboard
- 纯表单流程页
- 海报、朋友圈九宫格等纯营销平面视觉
- PPT / Keynote 演示文稿
- 非且慢品牌页面

如用户明确要求上述类型，应切换到更合适的 Skill，而不是硬套本规范。

---

# 2. Locked Content｜内容锁定（最高优先级）

> **铁律：除非用户明确授权，否则不得改动输入材料中的任何描述、文案、数据。**
>
> **内容锁定，视觉重做。**

本规则优先级高于“优化表达”“提升可读性”“增强营销感”“补全文案”“使页面更完整”等一般设计目标。

当用户提供原型、需求稿、PRD、HTML、截图、表格、Cursor / 其他 AI 生成页面或任何包含业务内容的输入时，默认进入：

> **Locked Content Mode（内容锁定模式）**

## 2.1 默认锁定范围

以下内容默认全部锁定，必须按输入原样保留：

- 标题、主标题、副标题；
- 正文描述、说明文字、备注；
- 模块标题、标签、按钮文案、提示语；
- 风险提示、活动规则、产品规则、合规文案；
- 表格内容、列表内容、图表标题与图表文字；
- 所有数字、金额、百分比、日期、时间、单位；
- 指标名称、数据来源、统计口径；
- 用户提供的其他业务描述。

## 2.2 默认禁止行为

未经用户明确授权，不得：

- 改写、润色、精简、扩写、总结；
- 补充、删除、合并或替换原文；
- 修改措辞、语气、按钮文字或标题；
- 修改数字、单位、日期、比例、金额或数据口径；
- 为了排版、营销感或页面完整性自行新增业务文案；
- 因为发现错别字、歧义、重复或疑似数据问题而自动修正。

**即使只是为了让页面更顺、更短、更美观，也不得擅自修改原始内容。**

## 2.3 允许的设计处理

在不改变任何原始内容的前提下，可以：

- 通过字号、字重、颜色、留白和分组建立视觉层级；
- 通过卡片、分割、背景区块重新组织视觉表达；
- 将原有数据重新设计为更合适的图表、Diagram、时间轴、配置图或其他可视化形式；
- 将同一段原文拆成多个视觉区域展示，但不得删字、改字或新增业务文字；
- 在用户允许的情况下调整模块顺序。

> **数据内容必须继承，数据的视觉表达方式必须重新判断。**

## 2.4 发现原文疑似错误时

如果发现输入内容可能存在：

- 错别字；
- 表达不顺；
- 重复；
- 歧义；
- 数据异常；
- 与常识不一致。

默认仍按原文输出，不得自动修正、补全或统一口径。

只有用户明确要求“纠错 / 优化文案 / 调整内容 / 修正数据”等时，才允许修改。

## 2.5 内容修改的唯一触发条件

仅当用户明确表达以下意图时，才能退出 Locked Content Mode：

- “帮我优化文案”；
- “可以润色 / 改写”；
- “可以调整措辞 / 标题”；
- “帮我纠错”；
- “可以补充缺失内容”；
- “允许调整内容结构”；
- “数据口径按你整理”。

若用户未明确授权，默认保持：

> **文案、描述、数据不动；版式、视觉、图表、可视化重做。**

---

# 3. Page Routing｜页面路由与目标判断

## 3.1 生成前必须完成的判断

```txt
1. 页面是什么类型？
2. 页面首先要让用户“理解什么”？
3. 页面是否还承担行动 / 转化目标？
4. 用户提供的内容忠实度要求是什么？
5. 数据是否需要重点可视化？
6. 是否有原型 / 参考稿 / 视觉参考？
7. 当前环境是否有品牌素材？
8. 最终输出格式是什么？
```

## 3.2 One Page, One Primary Communication Goal

每个页面必须有一个主要沟通目标。

注意：**主要目标不等于 CTA。**

示例：

| 页面 | 主要沟通目标 |
|---|---|
| 策略介绍 | 让用户理解策略逻辑与风险收益特征 |
| 红利罗盘 | 让用户理解当前信号及其含义 |
| 月月分红 | 让用户理解现金流来源与运行方式 |
| 充值活动 | 让用户理解活动价值并完成充值 |
| 财富报告 | 让用户快速理解资产状态与关键结论 |
| 账户诊断 | 让用户理解账户问题和改善方向 |
| 功能介绍 | 让用户理解功能价值和使用方式 |

## 3.3 CTA Conditional Rule｜CTA 条件规则

CTA 不再是业务页面的必选组件。

### 应设置强 CTA

当页面目标明确包含：

- 领取
- 充值
- 开通
- 参与
- 使用
- 提交
- 预约
- 购买 / 跟投（在合规和业务允许时）

### 可设置弱 CTA

当页面主要是理解型内容，但存在自然后续动作：

- 查看详情
- 查看当前配置
- 咨询顾问
- 了解更多
- 查看报告

### 可以没有 CTA

当页面主要用于：

- 策略说明
- 投教
- 研究解释
- 数据复盘
- 机制说明
- 内部或顾问讲解材料

禁止为了满足模板完整性强行加入“立即购买”。

## 3.4 Bottom CTA Rule｜按钮与吸底操作区

### Button Locked Component｜按钮锁定（高优先级）

当用户提供的原型、参考图、Figma、HTML 或现有页面已经明确出现按钮时，**该按钮及其吸底操作区默认属于 Locked Component**。

> **原按钮存在 → 原按钮样式优先。未经明确授权，不得重做按钮。**

默认必须保留：

- 按钮文案；
- 宽度、高度；
- 圆角；
- 背景色 / 渐变 / 描边 / 阴影；
- 字号、字重、行高；
- 内边距与左右外边距；
- Icon 与文字关系（如原稿存在）；
- 吸底容器的高度、背景、分割线、留白、安全区；
- 按钮与页面底部、次级操作、提示文案之间的位置关系。

禁止：

- 因为“增强营销感”将原按钮改成渐变、发光、加大、加粗；
- 因为页面主题变化而替换按钮颜色或形态；
- 擅自把“查看策略详情”等原文案改成“立即买入 / 立即购买”等；
- 在原按钮已经明确的情况下套用本 Skill 的默认 CTA 样式。

只有用户明确提出“优化按钮 / 修改 CTA / 重做吸底操作区 / 按统一组件替换”时，才允许退出 Button Locked Mode。

### Fallback Default｜仅当输入没有明确按钮样式时

若页面确实需要 CTA，且输入材料**没有给出可继承的按钮视觉样式**，才使用以下且慢基础默认值（移动端 1×）：

- 主按钮高度：44px；
- 圆角：22px；
- 字号：**17px**；
- 字重：**Regular / 400**；
- 行高：**25px**；
- 背景：`#1B88EE`；
- 文字：`#FFFFFF`；
- 左右容器内边距：16px；
- 吸底容器背景：`#FFFFFF`；
- 顶部分割线：`1px solid #EAEFF5`；
- 安全区：适配 `env(safe-area-inset-bottom)`。

默认组件只作为**无来源样式时的兜底**，不得覆盖用户已经确认的产品组件。

---

# 4. Information Architecture｜信息架构原则

## 4.1 Understanding First

先设计“理解路径”，再设计页面模块。

一个高质量业务页面应回答：

```txt
这是什么？
↓
为什么与我有关？
↓
它是怎么运作的？
↓
为什么可信？
↓
风险 / 限制是什么？
↓
我是否需要做下一步？
```

不同页面可以省略或重排，但不得机械套用“营销转化漏斗”。

## 4.2 One Screen, One Key Message

移动端长页优先保证连续理解。

要求：

- 一屏尽量聚焦一个核心观点。
- 一张卡片不承担多个无关主题。
- 长段落拆成标题 + 结论 + 辅助说明。
- 能图表化的关系不要全部写成长文字。
- 同一层级信息不宜超过 3–5 个并列重点。

## 4.3 Information Density

避免两种极端：

**过稀：**
- 大面积纯背景
- Hero 很高但没有有效信息
- 单个 icon 占据一整屏

**过密：**
- 一张卡塞满 6–8 个观点
- 一屏同时出现多个图表
- 文字、数据、图标层级冲突

原则：

> **高价值信息密度，而不是高元素密度。**

## 4.4 Card Usage

卡片是信息容器，不是页面默认装饰。

规则：

- 不要求每个模块都放白卡。
- 避免卡片套卡片产生“盒子堆叠”。
- 同一内容层级尽量只使用一层实体卡片。
- 二级信息可用分割线、浅底、局部色块、标签区分。
- 长内容页面允许“无卡正文 + 局部重点卡”的组合。

---

# 5. Strategy Framework｜Strategy 场景分支（非全局模板）

策略介绍是本 Skill 的一级核心能力，不属于 Marketing 的子类型。

策略页首先解决：

> **这是什么策略、为什么这样做、怎么运作、表现与风险如何、是否适合我。**

## 5.1 Strategy Base Modules

策略介绍页可从以下模块中按需选择，不要求全部出现：

```txt
策略认知
策略定位
核心理念
投资逻辑
配置结构
运行机制
资产角色
历史表现
收益来源
风险 / 回撤
不同市场环境表现
信号机制
现金流机制
适合人群
参与 / 使用方式
数据口径
风险提示
```

## 5.2 S1｜理念解释型 Strategy Philosophy

适用：

- 永久投资组合
- 长期配置
- 全天候
- 中西合璧
- 多元资产策略

推荐结构：

```txt
一句话认识策略
→ 核心理念
→ 配置框架
→ 为什么这样配置
→ 各类资产分别承担什么角色
→ 不同环境下如何协同
→ 长期收益 / 风险特征
→ 适合谁
→ 风险说明
```

视觉优先级：

1. 配置结构图
2. 资产关系图
3. 角色矩阵
4. 长期趋势 / 回撤图
5. 主题插画（仅用于建立认知氛围）

避免：只用三个 KPI 卡 + 大插画解释复杂配置逻辑。

## 5.3 S2｜数据表现型 Strategy Performance

适用：

- 有较完整历史业绩的策略
- 强调风险收益特征的策略
- 策略阶段性表现说明

推荐结构：

```txt
策略定位
→ 核心结论
→ 关键指标
→ 历史走势
→ 回撤 / 波动
→ 分阶段或市场场景表现
→ 数据说明
→ 风险提示
```

视觉原则：

> **Chart > Decoration**

避免将趋势数据重新做成大量孤立 KPI 卡。

## 5.4 S3｜资产配置型 Asset Allocation

适用：

- 股债配置
- 国内外配置
- 多资产配置
- 风险预算
- 杠铃策略

推荐结构：

```txt
配置目标
→ 配置了什么
→ 比例 / 范围
→ 每类资产承担什么角色
→ 资产之间如何互补
→ 配置带来的风险收益特征
→ 动态调整方式（如有）
```

视觉优先：

- 环形 / 堆叠配置图
- 资产角色卡
- 二维矩阵
- 风险贡献 Diagram
- 组合关系图

## 5.5 S4｜信号与动态策略 Signal / Timing

适用：

- 红利投资罗盘
- 市场深度仪
- 发车信号
- 择时 / 动态投入
- 估值信号

推荐结构：

```txt
当前信号
→ 当前建议 / 当前含义
→ 指标是什么
→ 指标如何形成
→ 不同信号分别代表什么
→ 对应行动规则
→ 历史验证（如有）
→ 局限与风险
```

视觉优先：

- 状态 Hero
- 仪表 / 信号卡
- 区间标尺
- 历史信号时间轴
- 信号与市场关系图

此类页面禁止为了“策略感”强行加入无关的大型风景插画。

## 5.6 S5｜现金流型 Cash Flow

适用：

- 月月分红
- 定取
- 养老现金流
- 周期领取
- 分红型投资方案

推荐结构：

```txt
一句话理解现金流
→ 钱从哪里来
→ 如何产生 / 分配
→ 投入与预计现金流关系
→ 历史依据 / 测算口径
→ 本金或净值如何变化
→ 长期运行方式
→ 风险说明
```

视觉优先：

- 现金流 Flow
- 月度时间轴
- 投入 → 资产 → 收益来源 → 领取 Diagram
- 测算器
- 年 / 月对照

必须明确：

- 分红 / 定取不等于固定收益。
- 历史分红或测算不代表未来。

## 5.7 S6｜长期计划型 Long-term Plan

适用：

- 长期定投
- 目标投资计划
- 退休 / 教育等长期投资方案
- 分批建仓

推荐结构：

```txt
目标
→ 时间
→ 投入方式
→ 配置方法
→ 市场波动时如何处理
→ 调整 / 再平衡机制
→ 长期路径
→ 风险与不确定性
```

优先使用时间轴、阶段图、目标路径图，而非纯产品卡堆叠。

---

# 6. Other Page Patterns｜其他业务 Pattern

## 6.1 M1｜活动转化型 Campaign

```txt
活动是什么
→ 用户可获得什么
→ 参与门槛
→ 怎么参与
→ 结果 / 权益如何发放
→ 规则与限制
→ CTA
```

适用于优惠券、充值、召回、节日权益等。

重点：

- 活动价值必须直观。
- 步骤要短。
- 规则不能藏。
- 金融活动仍需克制，禁止电商式过度刺激。

## 6.2 E1｜投教解释型 Education

```txt
用户问题
→ 核心结论
→ 原理解释
→ 示例 / 数据
→ 常见误区
→ 怎么应用
→ 风险提示
```

重点：帮助用户理解，不以转化为第一目标。

## 6.3 R1｜报告复盘型 Report

```txt
报告结论
→ 关键指标
→ 发生了什么
→ 为什么发生
→ 对用户意味着什么
→ 下一阶段关注点
→ 数据口径
```

报告页 CTA 可弱化或取消。

## 6.4 D1｜诊断型 Diagnosis

```txt
当前状态
→ 核心问题
→ 问题原因
→ 影响
→ 改善方向
→ 后续动作（如有）
```

禁止恐吓式表达。

## 6.5 F1｜功能介绍型 Feature

```txt
功能解决什么问题
→ 核心价值
→ 怎么工作
→ 使用步骤
→ 示例 / 效果
→ 限制 / 规则
→ 开始使用
```

## 6.6 B1｜权益与服务型 Benefit / Service

```txt
这项服务是什么
→ 用户获得什么
→ 服务如何发生
→ 谁提供服务
→ 使用 / 达标条件
→ 权益边界
```

---

# 7. Hero System｜首屏系统

Hero 不使用单一固定模板。必须根据页面任务选择 Hero 类型。

## 7.1 H1｜Atmosphere Hero

适合：

- 理念型策略
- 品牌陪伴
- 长期配置
- 节日 / 主题活动

特点：

- 文案 + 主题视觉共同建立认知。
- 插画或场景应服务主题语义。
- 左文右图是常用构图，但不是唯一构图。
- 主视觉不可遮挡标题或核心信息。
- Hero 与下方内容自然衔接。

仅 Atmosphere Hero 需要考虑场景层次、主体、光源、前后景完整性。

## 7.2 H2｜Information Hero

适合：

- 普通策略介绍
- 产品介绍
- 功能说明
- 投教专题

优先表达：

```txt
标题
一句话定位
核心标签 / 关键结论
必要的轻量视觉
```

不需要为了“视觉完整”强行制造大型场景。

## 7.3 H3｜Data Hero

适合：

- 当前信号
- 诊断结果
- 报告结论
- 关键指标就是页面核心的内容

优先表达：

```txt
当前状态 / 关键数字
结论
解释
必要状态视觉
```

Data Hero 中数据与结论优先于插画。

## 7.4 First-screen Density

首屏应尽量让用户看到：

- 页面是什么
- 一句话核心认知
- 至少一组有效信息

允许首张内容模块适度上浮进入首屏。

禁止：

- Hero 中下部大面积无效留白
- 只显示标题和装饰，核心内容全部落在第二屏
- 为了固定 400px 高度而拉长背景

Hero 高度由内容决定，不再强制固定区间。

---

# 8. Visual Language｜视觉语言

## 8.1 Brand Tone

整体气质：

- 专业
- 可信
- 宁静
- 克制
- 清晰
- 有温度但不低幼

金融页面应避免强刺激、电商化、博彩感、暴富暗示。

## 8.2 Qieman Foundation UI｜基础 Token

业务内容页必须继承且慢基础 UI 语言。颜色、字号、圆角、间距和基础组件不得每页自由发挥。

### Color Tokens（继承 L0）

```css
:root {
  --brand-primary: #1B88EE;
  --brand-primary-pressed: #0F78D4;
  --brand-primary-focus: #1580E0;
  --brand-primary-faded: #F0F6FF;

  --text-primary: #333333;
  --text-secondary: #606060;
  --text-tertiary: #999999;
  --text-disabled: #CCCCCC;
  --text-inverse: #FFFFFF;

  --semantic-error: #FA440C;
  --semantic-warning: #EA9500;
  --semantic-success: #07AD8F;

  /* 金融涨跌语义：继承 qieman-ui-design */
  --finance-rise: var(--semantic-error);   /* 涨 / 正收益 = 红 */
  --finance-fall: var(--semantic-success); /* 跌 / 负收益 / 回撤 = 绿 */

  --surface-page: #F9FAFB;
  --surface-card: #FFFFFF;
  --surface-card-subtle: #F9FAFB;
  --border-default: #D8D8D8;
  --border-primary-subtle: #9CCBF8;
}
```

图表默认色板按以下顺序取用：

`#69B1F4` → `#F88D72` → `#FBCA74` → `#7DD4C4` → `#68E0F3` → `#ADAFE8` → `#3A7BB8` → `#FAB6A5` → `#EDC273` → `#9CCBF8` → `#C8CAEF` → `#6B9CCA`。

### Color Hard Rules

- 标题 / 核心正文优先 `#333333`，不要自行发明近黑蓝、深灰蓝作为基础正文色。
- 次级正文优先 `#606060`。
- 辅助信息优先 `#999999`，但风险披露不得用禁用色或更浅颜色隐藏。
- 唯一主行动色为 `#1B88EE`。
- 暖色仅用于明确的数据比较、收益 / 风险语义或活动强调，不作为第二套主 UI 色。
- 金融涨跌必须遵循且慢 UI 语义：**涨 / 正收益 = 红 `#FA440C`；跌 / 负收益 / 回撤 = 绿 `#07AD8F`**。
- 不得把负收益、回撤或下跌状态画成品牌蓝；品牌蓝用于品牌、交互、适合/正向业务状态，不替代金融涨跌色。
- 同一页面的收益、回撤、涨跌箭头、表格正负值、图表涨跌状态必须共用同一金融语义 Token。
- 除明确业务语义外，不用绿色作为营销主视觉；绿色可以且应该用于金融“跌 / 负收益 / 回撤”语义。

## 8.3 Typography｜Foundation + Business Content Override

默认基于 **375px / 1× 移动端画布**。字体层级必须同时满足且慢基础 UI 和实际业务设计稿。

### Typography Priority｜字号优先级

```txt
1. 用户提供的 Figma / Sketch / 设计工具明确 Typography 标注
2. 本 Skill 已确认的 Business Content Typography Override
3. qieman-ui-design L0 Typography Token
4. 合理移动端默认值
```

**禁止从缩小后的长图截图反推精确字号后写成硬规则。** 长图截图只用于判断视觉层级和相对关系。

### Font Family

- 中文：`PingFang SC, MiSans, system-ui, -apple-system, sans-serif`
- 金融数字：`MiSans, DIN Alternate, PingFang SC, system-ui, sans-serif`
- 字体文件不是运行硬依赖，不输出字体文件。

### 已确认 Business Content Typography Overrides

以下数值来自实际 Figma / 设计工具明确标注，优先于 L0 默认值：

| 层级 | 字号 | 字重 | 行高 | 状态 |
|---|---:|---:|---:|---|
| 策略 / 产品 KV 主标题 | **30px** | **Medium / 500** | **120%** | 已确认 |
| 一级模块标题 | **20px** | **Medium / 500** | **140%** | 已确认 |
| 吸底主按钮文字 | **17px** | **Regular / 400** | **25px** | 已确认 |

### 其余文字使用 L0 可读 Token

未获得明确 Figma 标注时，不再使用此前视觉估算的 28 / 18 / 14 等值作为“参考稿精确字号”，而使用且慢 L0 可读 Token：

| Token / 场景 | 字号 | 字重 | 行高 |
|---|---:|---:|---:|
| 主要正文 `body` | **16px** | 400 | 1.55 |
| 次级正文 `body-sm` | **15px** | 400 | 1.50 |
| 图例 / 辅助说明 `caption` | **14px** | 400 | 1.45 |
| 时间 / 数据来源 `caption-sm` | **12px** | 400 | 1.45 |
| 风险 / 法律披露 `micro-legal` | **11px** | 400 | 1.45 |
| 指标核心数字 `number-lg` | **28px** | 700 | 1.12 |
| 次级数字 `number-md` | **22px** | 600 | 1.20 |

二级 / 卡片标题在暂无明确业务标注时优先使用 L0 `title-sm`：**18px / 600 / 1.4**；信息密度较高时可使用不低于 16px 的标题，但不得为了塞内容连续缩小。

### Typography Hard Rules｜阅读体验铁律

- **长段落正文禁止低于 15px。**
- 标准正文优先 16px；卡片次级正文优先 15px。
- 风险披露、费用说明、免责声明必须 **≥ 11px**。
- 数据来源、日期、图表脚注建议 **≥ 12px**；只有坐标轴等高密度图表内部辅助刻度可以到 10–11px。
- 禁止使用 8px / 9px 作为正式页面文字。
- 禁止为了适配卡片高度、压缩页面长度或塞入更多内容而缩小字号。
- 空间不足时优先增加高度、换行、调整布局或拆分视觉层级。
- 同一卡片 / 同一信息块尽量不超过 3 个字号层级。
- 字号必须与字重、行高成组使用；不能只抄字号而随意使用 700 / 800 等过重字重。

### Dense Data Mode｜高密度数据区

Dense Data Mode 仅允许用于**表格、图表内部**，不得扩散到正文：

- 表头 / 图例：11–12px；
- 表格正文：12–14px；
- 坐标刻度：10–11px；
- 数据来源：12px 优先；空间确有限制时最低 11px；
- 核心数字：14px 以上，重要数据优先 18 / 22 / 28px Token。

### Multi-device Readability

必须保证常见移动端宽度下稳定可读：320 / 360 / 375 / 390 / 414px。

- 小屏适配不得通过降低基础字号完成；
- 小屏优先减少并排项、允许换行、增加模块高度、调整图例位置；
- 触控按钮 / 输入控件高度不得低于 44px；
- 大屏可增加留白，但不随意放大或改变文字层级。

## 8.4 Spacing｜单一来源与固定间距

页面间距必须继承 `qieman-ui-design` 的 spacing tokens，**业务页面不得在局部自由发明 margin / padding**。

```css
:root {
  --space-xxs: 4px;
  --space-xs: 8px;
  --space-sm: 12px;
  --space-md: 16px;
  --space-lg: 24px;
  --space-xl: 32px;
  --space-xxl: 48px;
  --space-section: 64px;

  --page-x: var(--space-md);       /* 页面左右安全边距 = 16px */
  --card-gap: var(--space-md);     /* 连续白卡间距 = 16px */
  --section-gap: var(--space-lg);  /* 常规模块组间距 = 24px */
  --card-pad-x: var(--space-md);   /* 卡片水平内边距 = 16px */
  --card-pad-y: var(--space-md);   /* 卡片垂直内边距 = 16px */
}
```

硬规则：

- 页面左右安全边距固定从 `--page-x` 读取，不在 Footer、图表、卡片等局部另写 4px / 10px / 18px 等随机值。
- 同层级连续白卡之间固定使用 `--card-gap`，当前默认值为 **16px**；同类卡片不得出现某处 8px、某处 12px、某处 24px 的随机节奏。
- 模块标题与对应内容、模块组与模块组之间使用固定 spacing token；只有有明确视觉目的时才升级到更大一档。
- 模块组之间固定使用 `--section-gap`，当前默认值为 **24px**；不得因为局部样式覆写而失去整页一致性。
- 卡片内边距统一从 `--card-pad-x / --card-pad-y` 读取；信息密集场景如需更紧，仅允许使用已有 token 档位。
- 图表标题与图 ≥ 12px；图与说明 ≥ 8px。
- 正文行高按 Typography Token 执行，不通过压缩行高或缩小字号塞内容。
- **禁止为了修一个模块而覆盖全局 `.card`、`.footer`、`.section-head` 的间距，导致其它已正确模块回归。**

> **间距只有一个真源：qieman-ui-design tokens。业务 Skill 只组合，不重新定义。**

### 8.4.1 White Card Spacing Lock｜白卡间距硬锁定

- 同层级连续白卡：固定 **16px**。
- 模块组之间：固定 **24px**。
- 卡片与卡片的间距必须从 `qieman-ui-design` token 读取，不得在局部 class、特殊 section、图表卡、适合/不适合卡中自行覆盖成其他数值。
- 任何局部优化后，都要回看整页白卡节奏是否仍统一。

## 8.5 Card System

常规卡片优先继承 L0：

```css
.card {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 16px;
  border: none;
  box-shadow: 0 1px 6px rgba(51,51,51,.05);
}
```

默认不对每一张白色卡片统一描边。优先通过“浅灰页面底 + 白卡 + 固定间距 + 局部分割线”建立层级；如需轻微抬升，可使用克制的轻阴影（如 `0 1px 6px rgba(51,51,51,.05)` 或 L0 `card-soft`），不要自行添加厚重投影。

卡片规则：

- 一层卡片优先。
- 卡片内部二级分区优先用浅底、分割线、间距，而不是再套白卡。
- 同页圆角、阴影、边框保持一致。
- 全页面不建议出现“每张白卡都统一一圈描边”的做法；必要边线优先放在卡片内部的分割线、数据容器或局部说明盒子里。
- 不使用厚重悬浮阴影制造“营销组件感”。

## 8.6 Page Surface & Hero Transition｜页面背景与 KV 衔接

这是**通用业务页面基础表面与顶部承接规则**，不是某一个策略页模板。

- 页面基础背景：优先使用 `#F9FAFB` / `{colors.surface-page}`。
- 内容卡片：优先使用 `#FFFFFF` / `{colors.surface-card}`。
- 通过“浅灰页面底 + 白色卡片 / 白色内容区”建立层级。
- 重要结论、关键提示、方法说明可使用且慢 UI 的浅蓝、浅黄或低饱和语义底色做局部强调。
- 不使用每个模块一套大面积底色来制造层级。
- 不用厚重阴影代替间距和层级。

### 8.6.1 Transition Source of Truth｜顶部承接的唯一规则源

**Hero / KV 与正文如何衔接，由 `qieman-business-content-design` 负责。**

`qieman-marketing-visual-design` 只负责生成可兼容承接方式的 KV / Hero 视觉资产，不拥有正文容器结构的最终解释权。

`qieman-insurance-design` 等垂类 Skill 可以提供默认建议，但最终页面承接结构仍由本 Skill 执行。

### 8.6.2 Transition Mode｜承接模式

页面采用“顶部 Hero / KV + 下方正文”结构时，必须选择明确的 `transition_mode`：

```txt
auto
overlay-card
soft-gradient
flat-spacing
```

#### A. `overlay-card`｜卡片压接式承接

默认用于：
- 营销活动页
- 策略介绍页
- 产品介绍页
- 首屏需要承接核心说明卡 / 数据卡 / 亮点卡的页面

核心规则：
- Hero / KV 底部与正文之间必须存在**独立的承接区**。
- 承接区默认高度：**56–88px**。
- 默认推荐值：**64px**。
- 当 Hero 信息密度较高或首卡内容较重时，可扩展到 **80–88px**。
- 首张核心白卡必须**部分压在承接区上**，不能完全掉入正文区域。
- 首卡推荐上移：**20–28px**，默认 **24px**。
- 正文主 Surface 顶部圆角默认：**20px（1倍图）**。
- 首张核心白卡默认圆角：**16px**。
- 承接区不可只是空白，至少应由以下两种关系共同形成：
  - Hero 底部渐变 / 雾化
  - 正文 Surface 圆角
  - 首卡压接
- 视觉目标：像“内容从 Hero 中自然承接下来”，而不是 Hero 结束后重新起一张页面。

推荐结构：

```txt
Hero / KV
↓
56–88px Transition Zone
↓
首张核心卡上移 20–28px，压入 Transition Zone
↓
正文 Surface / 后续 Section
```

#### B. `soft-gradient`｜柔和渐变式承接

默认用于：
- 保险页
- 医疗 / 家庭保障页
- 服务陪伴型页面
- 强阅读型内容页

核心规则：
- Hero 底部通过浅蓝 / 浅白 / 极浅灰 / 低饱和暖白自然过渡到正文。
- 过渡区默认高度：**48–72px**。
- 正文主 Surface 可使用顶部 **20px** 圆角，但圆角不是唯一主语义。
- 首张核心卡可以轻压接，也可以紧随 Surface 顶部进入，但不得完全与 Hero 脱节。
- 不使用明显色带、重边线、脏灰过渡或突然变白。
- 保险页面优先表达“安心、专业、可信赖、连续”。

#### C. `flat-spacing`｜平接留白式承接

默认用于：
- 投教
- 报告
- 偏内容型专题
- 信息密度较高、强调阅读性的页面

核心规则：
- 不要求圆角，也不要求大面积渐变。
- 通过 Surface 切换、24px 模块节奏、轻分割或留白完成过渡。
- 可以是清晰平接，但必须有明确设计目的。
- 禁止“无设计的硬切”。

### 8.6.3 Auto Routing｜自动路由

当用户没有指定 `transition_mode` 时：

```txt
营销 / 策略 / 产品       → overlay-card
保险 / 医疗 / 家庭保障   → soft-gradient
投教 / 报告 / 内容专题   → flat-spacing
无法判断                 → overlay-card
```

注意：自动路由是默认建议，不是死模板。

### 8.6.4 Transition Priority｜冲突优先级

承接方式冲突时按以下顺序执行：

```txt
用户明确指定
>
当前任务已确认 / Locked Transition
>
垂类 Skill 默认值
>
Page Type 自动路由
```

一旦用户确认“这个衔接样式正确”，则视为 **Locked Transition**，后续局部迭代不得随机切换承接方式。

### 8.6.5 Transition Composition Guard｜承接构图强约束

无论选择哪种模式：

- 不允许 Hero 结束后直接切换正文白底，没有承接层。
- 不允许承接区过短，造成明显断层。
- 不允许承接区只是纯空白。
- 不允许首张核心卡完全落入正文区，与 Hero 视觉脱节。
- 不允许大空洞、过度负 margin、正文内容压住 Hero 高权重主体。
- 不允许多层浮卡、圆角互相穿插或“卡片套卡片”制造复杂层级。
- 不为了做承接而改变原始业务文案、数据、CTA、风险提示。
- 不为了过渡效果重构下方正文业务模块。
- Hero 底部高权重主体必须避开可被首卡覆盖的区域。
- 同层级连续白卡仍遵循 **16px**。
- 模块组仍遵循 **24px**。

> **承接层是页面结构的一部分，不是额外装饰。**


## 8.7 Semantic Layout Rules｜业务关系决定视觉结构

> **并列就并列，流程才用流程，重点才用强调色。**

- 只有存在明确顺序、阶段、进阶、时间关系时，才使用 `01 / 02 / 03`、Stepper、Timeline、进度线。
- 并列观点、并列特色、并列买入方式不得伪造成流程。
- “策略特色”等并列信息可使用有语义的彩色 Icon + 标题 + 正文独立展现，不强制编号。
- 分区标题前的独立编号（如单独一枚 `1` / `2` 小标签）不是必需项；如果会拉高 section 高度、打断节奏或制造额外留白，应直接去掉，或改成不额外占高的紧凑样式。
- “怎么买入”等若只是多个并列方案，不得使用纵向进度线；优先使用**有颜色的功能 Icon + 标题 + 描述**。
- 文案默认保持统一左对齐；无明确设计目的时不要随机改变对齐方式。
- “适合”使用品牌蓝 / 蓝色体系；“不适合”使用明确的红色 / 对比色体系，不使用灰色弱化否定语义。

### 8.7.1 Equal-Weight KPI Rule｜同层级核心数据等权

同一组并列核心指标（例如：累计收益、年化收益、最大回撤）默认视为**同层级 KPI**。

硬规则：

- 同层级 KPI 的数字字号、字重、行高、基线和视觉权重保持一致。
- 不允许为了“制造重点”把第一项做成超大数字、其余两项缩小，造成大大小小的视觉压力。
- 只有当业务明确说明某一项是“唯一主指标”时，才允许建立主次层级。
- 收益 / 正收益使用金融红 `#FA440C`；回撤 / 负收益使用金融绿 `#07AD8F`，但颜色差异不得伴随字号差异。
- KPI 卡应优先通过对齐、留白、语义色和标签区分，而不是通过夸张字号区分。
- 320 / 360 / 375 / 390 / 414px 下，优先缩短标签、合理换行或增加容器高度，不通过随机缩小某一项数字解决空间问题。

## 8.8 Layout Alignment & Text Width｜对齐与正文可读宽度

- 页面不得出现明显错位、漂移、压线、遮挡、重叠或视觉中心偏移。
- 图表柱体、柱顶数值、X 轴标签必须共享同一中心锚点。
- 多行类目名称使用固定宽度 / 固定高度标签区，不得因换行导致柱体与标签错位。
- Grid / Flex 子项需要可收缩时使用 `min-width: 0` / `minmax(0,1fr)` 等安全结构。
- **任何正文不得出现单字逐行换行、窄列竖排式换行。**
- Icon + 标题 + 正文组件中，标题与正文必须位于可伸缩的内容容器中；空间不足时优先改为上下结构、增加高度或正常换行。
- 不得通过压缩正文列宽或缩小字号解决布局问题。

## 8.9 Business Expression Layer｜克制的业务传播感

业务内容页不能退化成后台说明页或纯信息文档。Strategy / Product / Marketing 页面允许在不改文案、不改锁定组件的前提下增加**克制的业务传播感**。本层只负责页面内部的信息节奏与重点表达，**暂不负责 AI 背景图 / KV 插画生成**。

- 每页优先建立 1–3 个视觉重点，不把所有模块做成同等权重；
- 关键收益、相对优势、修复效率、持有体验等结论可通过**大数字 + 小面积强调底色 + 简洁图形关系**强化；
- 图表不能只有“标准组件感”，应与对应业务结论形成“图表 + 结论”组合；
- 允许浅蓝、浅黄、低饱和暖色做局部重点区，不通过整页换底色制造营销感；
- 可以通过层级、留白、数据对比、结论强化提升传播效率，但不得为了“更营销”修改按钮、文案、数据、业务结构或锁定组件；
- 不使用金币、暴富符号、夸张箭头、强促销贴纸等电商化视觉。

> **传播感来自信息重点和阅读节奏，而不是背景图或装饰堆叠。**

## 8.10 Stable Foundation & Regression Guard｜稳定骨架与回归保护

本规则用于解决“刷新一次、重新生成一次，已正确的地方又变错”的问题。

### 固定的是规则，不是某一张页面模板

本 Skill **不固定《日富一日》《锦上添花》或任何单一策略页长相**。固定的是：

- qieman-ui-design 的颜色、间距、字体、圆角、基础组件 Token；
- 页面背景与白卡关系；
- 按钮锁定规则；
- Footer / 风险提示基础规则；
- 金融涨跌语义；
- 对齐、正文可读宽度、移动端安全边距；
- 已经由用户明确确认的当前任务局部组件与布局。


### Source Prototype ≠ Locked Layout｜原型不自动成为锁定布局

`Locked Layout` 只在以下情况成立：

- 用户明确说“这个样式可以”；
- 用户明确说“这里是对的 / 保持这个版本”；
- 当前任务已经进入基于已确认设计稿的局部迭代；
- 用户明确要求沿用当前布局、视觉或构图。

**第一次读取需求 HTML / PM 原型 / Cursor 页面时，输入本身不得自动成为 Locked Layout。**

> 用户上传 HTML ≠ 用户认可其视觉。  
> Requirement Source 只锁定业务事实，不锁定视觉表现。

### 当前任务内的 Locked Layout / Locked Component

一旦用户明确说某部分“这个样式可以”“这里是对的”“保持这个版本”，该部分立即进入锁定状态。

后续迭代：

```txt
只改用户明确指出的问题模块
↓
其余已确认区域保持 DOM 关系、间距、颜色、图标、Footer、按钮和视觉样式不变
↓
不得为了方便重写整套 CSS 或重构页面骨架
```

禁止：

- 修改 A 时连带重写全局 `.card`，导致 B/C 卡片间距变化；
- 优化首屏时改坏 Footer；
- 修间距时替换已经确认的图标样式；
- 重新生成页面时随机改变按钮、颜色、圆角或模块关系；
- 用“整体重构”代替局部问题修复。

### Regression Gate

每一轮输出前必须对比上一版已确认状态，至少检查：

- 页面背景是否仍正确；
- 卡片颜色与间距是否仍正确；
- Hero→正文衔接是否回归；
- 金融涨跌色是否回归；
- 图标样式是否被无意替换；
- Footer / 风险提示边距是否回归；
- 按钮是否被修改；
- 已确认模块是否出现新的错位、溢出、单字竖排。

出现“优化 A 导致已确认 B 退化”，视为**版本回归失败**，必须修复后再交付。

---

# 9. Data Visualization｜数据可视化路由与协作

本 Skill 负责判断“哪些内容应该数据化”，但**不重新定义图表视觉规范**。在完整 `qieman-skills` 环境中，只要命中真实定量数据可视化场景，应优先读取并调用当前版本 `qieman-chart-design`；本节仅保留路由原则与降级规则。

```txt
真实定量数据 / 比例 / 时间序列 / 绩效 / 回撤 / 对比 / 分布 / 相关性
→ qieman-chart-design

策略逻辑 / 业务关系 / 概念模型 / 机制示意
→ qieman-business-content-design + qieman-marketing-visual-design
```

### 9.0 Chart Delegation Contract｜图表委托契约

以下内容默认进入 `qieman-chart-design`：

- 收益率、年化收益、超额收益；
- 最大回撤、波动率、风险收益对比；
- 净值走势、收益曲线、时间序列；
- 资产 / 行业 / 区域占比；
- 前后变化、阶段变化、同类比较；
- 排名、分布、相关性、矩阵；
- 柱状图、条形图、折线图、面积图、饼图、环形图、散点图等真实数据图表。

以下内容**不要因为“看起来像图”就强行进入 Chart Skill**：

- 杠铃策略、资产角色、业务关系；
- 用户旅程、服务流程；
- 概念框架、机制解释；
- 非定量的空间 / 结构示意。

这类内容由 Business Content 建立语义结构，再由 Marketing Visual 负责成熟视觉表达。

### 9.0.1 Data Integrity Gate｜数据完整性门禁

`qieman-chart-design` 只能使用需求资料真实提供的数据。

- 不得为了“补完整走势图”推测、插值或虚构时间序列；
- 不得从静态图肉眼反推精确数据并当作原始数据；
- 若资料只提供静态走势图而没有底层序列：优先保留该图作为原始证据，并在页面中重新设计其容器、标题、说明与层级；若任务必须重绘，则应提示补充原始数据；
- 不得改变数值、单位、正负方向、统计区间或比较口径；
- 来源之间存在口径差异时，不主动“纠正”或合并，分别保留原来源信息。

### 9.0.2 Foundation Semantic Contract｜金融语义优先

Chart Skill 的系列色与视觉表现仍受 Foundation 约束：

- 正收益 / 上涨遵循 `foreground/rise`；
- 负收益 / 回撤遵循 `foreground/fall`；
- 品牌蓝用于主系列 / 中性策略系列，不得替代涨跌语义；
- 风险、警告、数据来源与免责声明保持 Foundation 的可读性要求。

业务内容中存在明确的数据关系时，应优先考虑数据可视化，并结合业务结论进行页面化设计。

## 9.1 Chart Selection by Meaning

| 数据关系 | 推荐表达 |
|---|---|
| 类别比较 / 排名 | 柱状图 / 条形图 |
| 时间趋势 / 净值走势 | 折线图 / 面积图 |
| 占比 / 部分与整体 | 环形图 / 堆叠条 |
| 相关性 / 风险收益二维关系 | 散点图 / 象限图 |
| 密度 / 矩阵 | 热力图 |
| 分布 | 箱线图 / 直方图 |
| 资产角色 / 配置逻辑 | Allocation Diagram / Matrix |
| 现金流 | Flow / Timeline |
| 过程阶段 | Timeline / Stepper（仅在真实顺序存在时） |
| 当前信号 | 状态卡 / 标尺 / Gauge |
| 前后变化 | 对比图 |

选择图表类型时以“用户要理解的关系”为第一依据，不机械继承原 HTML 已有图表。

## 9.2 Qieman Chart Palette

图表优先从且慢图表色板取色，不自由发明新系列色：

`#69B1F4` → `#F88D72` → `#FBCA74` → `#7DD4C4` → `#68E0F3` → `#ADAFE8` → `#3A7BB8` → `#FAB6A5` → `#EDC273` → `#9CCBF8` → `#C8CAEF` → `#6B9CCA`。

使用规则：

- 蓝色优先承载品牌 / 策略主体；
- 珊瑚红 / 暖色可用于对比、收益或重点系列；
- 中性基准可使用且慢 UI Neutral 色，不必强行占用彩色系列；
- 同一图表避免使用过多颜色，系列越少越好；
- 正负收益、风险状态需遵循业务语义，不能只按色板顺序机械分配。

## 9.3 Chart + Insight｜图表与营销结论组合

策略介绍页的数据表达默认不是“孤立图表”。优先采用：

```txt
图表标题 / 图例
↓
主体图形
↓
1 个核心结论 / 相对优势
↓
必要的数据来源、口径、风险说明
```

- 关键结论可使用浅蓝 / 浅黄等小面积强调底色；
- 重点数字可适度放大，但不能压过图表本身；
- 可加入极少量图形装饰增强记忆点，但不得改变数据含义；
- 图表与结论应共同回答一个问题，避免图在上面、文案在下面但互不关联。

## 9.4 Chart First, KPI Second

当用户需要理解“变化、比较、构成、关系”时：

> 优先使用图表，不要把所有数据拆成 KPI 数字卡。

KPI 更适合回答：

- 当前值是多少；
- 关键结果是多少；
- 页面最重要的 1–3 个数字是什么。

## 9.5 Mobile Chart Rules

- 默认适配 343px 左右的移动端内容区；
- 同屏不宜出现多个复杂图表；
- 图例数量尽量控制；
- 轴标签不得重叠、截断或漂移；
- 关键值可直接标注；
- 饼图类别过多时改用列表 + 条形 / 堆叠；
- 图表必须保留输入中已有的数据时间、口径、来源；
- 图表高度由标签长度和可读性决定，不得为压缩页面而强制缩短。

## 9.6 Chart Alignment Hard Rule

- 柱状图每根柱体、柱顶数值、X 轴标签必须严格居中对应；
- 多行类目标签必须预留固定高度，不允许侵入绘图区；
- 图例、绘图区、坐标轴、标签和说明需要共享统一容器边界；
- 标签过长时优先换行、增加高度、调整布局，禁止缩成 8px / 9px 或产生错位；
- 图表在 320 / 360 / 375 / 390 / 414px 下必须保持可读，不得发生水平溢出或视觉对象错配。

## 9.7 Financial Chart Integrity

禁止：

- 修改坐标轴制造夸张视觉但不提示；
- 改变原始占比比例；
- 将负收益画成正收益；
- 擅自平滑掉关键波动；
- 编造缺失数据；
- 用 3D 柱体、透视、面积夸张等方式误导比较关系。

## 9.8 Implementation Preference

单文件 HTML / Portable Mode 优先：

1. 内嵌 SVG / CSS / Canvas；
2. 环境明确支持时使用 Chart.js / D3 等；
3. 不得因为 CDN 或外部库不可用导致图表缺失。

实现方式服从最终稳定渲染，不要求为了“使用图表库”而引入不必要依赖。

---

# 10. Icon & Asset System｜图标与素材系统

## 10.1 Core Principle

**品牌资源包不是运行硬依赖。**

资源缺失只允许造成“视觉资产降级”，不得造成任务执行失败。

## 10.2 Asset Mode Detection

页面生成前判断：

```txt
品牌素材可访问？
├─ 是 → Brand Asset Mode
└─ 否 → Portable Mode
```

不要求用户手动声明模式。

## 10.3 Brand Asset Mode

当 `assets/`、品牌图标、人物、插画或官方素材可访问时：

1. 语义准确的官方资产优先复用。
2. 已有高质量资产不重复生成。
3. 同一页面不得混用明显不同的图标风格。
4. 资产必须服务信息表达，不因为“库里有”而强行使用。
5. 资源路径必须真实可访问。

**优先复用 ≠ 强制滥用。**

如果现有 Icon 与业务语义不匹配，应使用更准确的 Portable 方案或新增符合系统规范的资产。

## 10.4 Brand Logo Rule｜品牌标识规则

品牌 Logo / Wordmark 属于**官方品牌资产**，不属于通用 UI Icon 体系。

当页面出现明确的品牌主体或机构主体，例如：

- 盈米基金
- 且慢
- 盈米研究院
- 盈米 AI 开放平台
- 其他品牌素材包中已经存在的官方机构 / 产品标识

在品牌识别位必须优先调用素材包中的官方 Logo、Wordmark 或品牌标识素材。

### 10.4.1 必须优先使用官方 Logo 的位置

包括但不限于：

- 页面顶部品牌区
- Hero / KV 中的品牌识别位
- 机构介绍卡片
- 团队介绍主卡
- “由某机构管理 / 出品 / 提供”的品牌归属区
- 页面底部品牌归属区

正文段落、风险提示或普通说明文字中仅出现机构名称时，不要求重复展示 Logo。

### 10.4.2 禁止行为

- 禁止使用 Remix Icon 代替品牌 Logo。
- 禁止使用通用图形、字母组合或 CSS 图形冒充官方 Logo。
- 禁止让模型自由绘制、猜测或生成“类似”的盈米基金、且慢、盈米研究院等品牌 Logo。
- 禁止因为已有一个通用 Icon，就用它替代明确的品牌 / 机构标识。
- 禁止引用不存在或不可访问的 Logo 文件路径。

### 10.4.3 Logo Fallback

如果当前环境未提供品牌素材包、Logo 文件不可访问或无法稳定加载：

1. 不得阻塞页面生成；
2. 不得伪造 Logo；
3. 使用标准品牌文字作为降级方案，例如“盈米基金”“且慢”“盈米研究院”；
4. 保留合理的品牌识别位，待正式素材可用时可直接替换。

核心原则：

> **品牌 Logo 缺失时可以降级为标准文字，不可以降级为伪造 Logo。**

### 10.4.4 Logo 与 Icon 的职责边界

```txt
明确品牌 / 机构身份 → 官方 Logo / Wordmark
通用功能 / 信息 / 操作 → Remix Icon
业务专用但非品牌标识 → 官方业务资产或定制 SVG
数据关系 / 策略机制 → Chart / Diagram
```

---

## 10.5 Portable Mode｜无资源包降级模式

触发情况：

- 只上传了 `SKILL.md`
- 平台有包体大小限制
- `assets/` 未上传
- 文件路径不可访问
- 外部字体 / CDN 不可用

此时必须继续完成设计。

图标优先级：

```txt
1. inline SVG
2. 环境中可稳定使用的 Remix Icon / 通用图标库
3. CSS 几何图形 / 状态符号
4. 通过排版、数字、图表表达，不使用 icon
```

禁止：

- 因资源缺失停止生成。
- 要求用户必须重新上传资源才能继续。
- 引用不存在的本地路径。
- 输出破图或空白 icon。
- 使用 emoji 替代正式业务 icon。

## 10.6 Remix Icon Usage

通用 UI / 功能 / 信息图标默认使用 Remix Icon v4.6.0；品牌 Logo 不属于通用图标。

**图标稳定性规则：**

- 同一页面不混用 Emoji、Remix、Material、不同风格 SVG 等多套图标语言。
- 一旦用户确认某组图标样式正确，当前任务后续迭代必须保留，不得因重新生成随机替换。
- 修间距、Footer、图表或文案布局时，不得顺带重绘已确认图标。
- 只有用户明确要求“重做图标 / 更换图标风格”时，才进入 Icon Redesign。

且慢通用 UI Icon 默认以 **Remix Icon v4.6.0** 为基础视觉体系。

- 官方参考：`https://remixicon.com/`
- Webfont CDN：`https://cdn.jsdelivr.net/npm/remixicon@4.6.0/fonts/remixicon.css`
- 默认使用 `-line` 线性风格；仅选中 / 成功 / 强调状态可少量使用 `-fill`。
- 默认图标尺寸 20px；常用 16 / 20 / 24 / 32px；图标按钮热区 40–44px。
- 同页禁止混用 Font Awesome / Material / Lucide / Emoji 作为正式通用 UI 图标。

Remix Icon 可作为 Portable Mode 的常规 UI icon 体系。

适合：

- 功能入口
- 步骤
- 列表
- 风险提示
- 标签
- FAQ
- CTA 辅助

不应单独承担：

- 大型 Hero 主视觉
- 高价值主题插画
- 复杂业务 Diagram

## 10.7 Illustration Usage

插画应回答一个明确问题：

> “这个画面帮助用户理解了什么？”

若回答不出来，应取消或弱化插画。

策略页尤其遵循：

- 有复杂数据 → 数据优先
- 有机制关系 → Diagram 优先
- 有抽象理念 → 插画可以辅助
- 有当前状态 → 状态视觉优先

---

# 11. Interaction｜交互规则

长业务页可按内容需求加入轻量交互：

- Tab
- 锚点导航
- 滚动吸顶
- 展开 / 收起
- FAQ
- 测算器
- 状态切换
- 金额切换
- 图表 Tooltip
- 规则弹层

## 11.1 Sticky Navigation

当页面存在 3 个以上明确一级内容板块，且用户需要快速定位时，可使用滚动吸顶导航。

要求：

- 导航层级必须与页面信息架构一致。
- 不把内容模块包进错误的导航层级。
- 当前区块状态清晰。
- 吸顶高度克制，不遮挡有效内容。

## 11.2 Interaction Degradation

交互失败时，页面核心信息仍必须可阅读。

---

# 12. Mobile Layout & Output｜移动端与交付

## 12.1 Default Mobile Canvas

默认针对 App WebView / 移动端长页：

```css
html, body {
  margin: 0;
  width: 100%;
  min-height: 100%;
  overflow-x: hidden;
}

body {
  display: flex;
  justify-content: center;
  background: #E8F1FE;
}

.page {
  width: 100%;
  max-width: 375px;
  min-height: 100vh;
  margin: 0 auto;
  overflow: hidden;
  background: #F4F8FF;
}
```

默认：

- 设计基准：375px
- 页面安全边距：16px
- 常规内容宽度：343px
- 高度：按内容自然延展
- 禁止横向滚动

如果用户明确指定 750 / 1125 等设计稿宽度，应按用户尺寸执行，而不是强制 375px。

## 12.2 Output Modes

本 Skill 支持多种输出：

```txt
mobile-html       默认，可直接预览的移动端单文件 HTML
h5                移动端 H5 页面
app-long-page     App 业务长页视觉方案
visual-spec       页面结构 + 视觉规范
prototype         轻交互原型
```

### 默认规则

当用户要求：

- “生成页面”
- “设计 H5”
- “输出 html”
- “生成可交互界面”

且未指定其他技术栈时，默认输出：

> **完整可运行单文件 HTML。**

## 12.3 Single-file HTML

默认验证版 HTML：

- 包含 `<!DOCTYPE html>`、`head`、`style`、`body`。
- CSS 内联在 `<style>`。
- 必要 JS 内联在 `<script>`。
- 不依赖 npm / webpack / vite。
- 核心内容不依赖远程图片才能成立。
- 关键 icon / 图表优先 inline SVG。
- 可以直接浏览器打开。

如果用户提供本地资产并要求使用，可以使用真实相对路径，但必须确保文件随交付包存在。

---

# 13. Copy & Compliance｜文案与金融可信

## 13.1 Tone

页面表达应：

- 专业但不生硬
- 清楚而不炫技
- 安抚但不制造虚假安全感
- 有解释感
- 有陪伴感
- 不制造焦虑

## 13.2 Prohibited Expressions

避免：

- 稳赚
- 保本（除非合法产品事实且原文明确）
- 闭眼买
- 错过血亏
- 必涨
- 一定赚钱
- 抄底神器
- 躺赢
- 无脑跟投
- 最强策略
- 稳赚不赔

## 13.2.1 Sticky CTA Strong Contract｜吸底 CTA 强约定

移动端业务内容页的固定吸底 CTA 属于**系统级强锁定组件**。它约束的是“吸底区域本身”，**不等于全页只能出现一个按钮**。

### A. Sticky CTA｜固定吸底主操作

吸底区域默认只允许 **1 个整行主 CTA**：

- 左右安全边距：`16px`
- 高度：`50px`
- 圆角：`border-radius: 999px`
- 文案：`17px / 25px / Regular / 400`
- 主色：`#1B88EE`
- 按下态：`#0F78D4`
- 吸底容器考虑 `safe-area-inset-bottom`
- 不允许双按钮、半宽按钮、小按钮、左信息 + 右 CTA 等旧形态

推荐 CSS：

```css
.sticky-cta {
  width: 100%;
  height: 50px;
  border: 0;
  border-radius: 999px;
  background: #1B88EE;
  color: #FFFFFF;
  font-size: 17px;
  line-height: 25px;
  font-weight: 400;
}
.sticky-cta:active {
  background: #0F78D4;
}
```

### B. In-flow / Contextual CTA｜正文业务模块内按钮

**Sticky CTA 的存在，不排斥正文业务模块中的 CTA。**

当 Requirement Source 中已经存在以下业务模块按钮时，必须保留其业务动作：

- 产品卡按钮
- 报价卡按钮
- 权益卡按钮
- 方案卡按钮
- 购买 / 投保 / 领取 / 查看详情等模块内操作

这类按钮属于 **In-flow / Contextual CTA**，作用是让用户在阅读到对应业务信息时立即操作；与底部 Sticky CTA 的“全程可达”职责不同。

规则：

- 不得因为页面已有 Sticky CTA 而删除原需求中的模块内按钮。
- 不得把原本存在的模块内 CTA 擅自改成纯展示。
- 可以与 Sticky CTA 使用相同操作文案，例如产品卡「立即投保」 + 底部「立即投保」。
- 模块内按钮样式可以根据其业务模块设计，但不得冒充 Sticky CTA 系统组件。

### C. Hero / KV CTA｜头图按钮

Hero / KV 区域**不得擅自新增 CTA**。

只有以下情况允许出现：

1. Requirement Source 明确包含 Hero CTA；
2. 用户明确要求 Hero 中保留 / 新增 CTA；
3. 当前任务已确认该 Hero CTA 为 Locked Component。

否则：

- Hero 只负责标题、卖点、主视觉、必要的价格或状态信息；
- 不因为“强化转化”擅自增加「立即购买 / 立即投保 / 立即领取」等按钮。

### D. CTA Role Priority｜角色优先级

```txt
Requirement Source 中已有模块内 CTA
→ 必须保留

Hero CTA
→ 仅在原需求明确存在或用户明确要求时出现

Sticky CTA
→ 始终执行系统级吸底样式强约束
```

### E. Radius Lock｜圆角锁定

固定吸底 CTA 的圆角属于系统组件强约束，不得继承普通页面 Radius Token。

禁止：

- `8px / 12px / 16px / 20px` 等普通卡片圆角；
- 普通圆角矩形吸底按钮；
- 双吸底按钮；
- 半宽吸底按钮；
- 左侧产品信息 + 右侧吸底按钮；
- 输入原型中的旧吸底样式。

> **Sticky CTA 只锁定吸底组件本身；不得以此为理由删除 Requirement Source 中已有的正文业务 CTA。**


## 13.3 Risk Disclosure｜风险提示与 Footer 锁定

涉及投资、策略、测算、收益、历史表现时：

- 用户提供的风险提示、数据口径、来源、日期等内容必须原样保留，属于 Locked Content。
- 已经存在且被用户确认正确的 Footer / 风险提示结构，属于 Locked Foundation Component，后续局部优化不得改写。
- Footer 左右边距必须继承 `--page-x`，不得出现 4px 等脱离页面安全边距的局部值。
- Footer 与上一模块的距离使用 spacing token，不因其它模块 CSS 覆盖而改变。
- 风险提示字体不得低于 11px，且不得通过过浅颜色、折叠或隐藏降低可读性。
- 历史表现不得暗示未来必然结果。
- 测算应保留原始假设和来源。
- 若输入没有提供法务 / 风险文案，不得为了“页面完整”自行编造正式合规条款；需要时提示用户补充。

活动页如原始需求包含以下信息，必须保留：

- 活动时间
- 参与条件
- 发放规则
- 限制条件
- 其他必要规则

---

# 14. Source Interpretation｜输入材料身份与视觉隔离

用户提供 PRD、需求 HTML、低保真原型、业务方页面、Cursor / 其他 AI 生成页面、截图或现有页面时，必须先判断其身份。

## 14.0 Source Mode｜输入模式

支持三种模式：

```txt
framework-locked-redesign
requirement-only
visual-continuation
```

### Source Authenticity Gate｜输入身份判断（强制）

不要仅凭“文件扩展名是 HTML”就自动锁定原结构。先判断输入在当前任务中扮演什么角色：

```txt
已确认产品 / 业务框架的 HTML、原型、设计稿
→ framework-locked-redesign

PDF / Word / 内容稿 / PRD / 粗线框
→ requirement-only

AI 加工 HTML / 临时 demo / 业务方仅用于承载文案与数据的 HTML
→ 默认视为 Requirement Source；除非用户明确要求框架不变，否则进入 requirement-only
```

判断依据优先看用户语义，而不是文件格式。

- 用户说“框架 / 模块 / 交互已经确认” → 锁框架；
- 用户只说“基于这份需求资料重新设计” → 先抽取业务真源，再自主建立页面 IA；
- 用户说“沿用现在这版，只改某处” → `visual-continuation`。

### A. `framework-locked-redesign`｜业务 HTML 默认模式

当输入是顾问、市场、内容、保险、产品运营等团队已经确认业务内容与框架的 HTML，或用户明确要求：

- “内容、框架不变”
- “模块顺序不变”
- “业务逻辑不变”
- “只重新设计视觉”
- “不要沿用原型表现，但结构需求保持”

默认进入：

```txt
source_mode = framework-locked-redesign
```

此时：

> **HTML 既是 Requirement Source，也是 Framework Contract；但不是 Visual Template。**

### Framework Contract｜框架锁定内容

必须保留：

- 全部原始文案；
- 全部数据、金额、百分比、日期、单位；
- 业务模块数量；
- 业务模块顺序；
- 模块之间的业务关系；
- 产品 / 策略 / 活动逻辑；
- CTA 文案、动作与出现位置所承担的业务角色；
- 交互状态与必要流程；
- 风险提示、数据来源、合规内容。

默认禁止：

- 调换业务模块顺序；
- 跨模块合并业务内容；
- 把一个业务模块拆成新的业务模块；
- 删除原有内容；
- 新增业务结论；
- 为视觉效果改变产品逻辑；
- 将原本属于 A 模块的数据移动到 B 模块。

允许重新设计：

- Hero / KV 视觉；
- 页面背景与氛围；
- Hero → 正文衔接；
- 一级标题体系；
- 卡片视觉系统；
- 同一业务模块内部的版式；
- 同一模块内部的数据可视化方式；
- Icon / Illustration；
- 信息层级与重点表达；
- spacing、圆角、阴影、分割、留白；
- 同一模块内部文字 / 图表 / Diagram 的组合方式。

核心原则：

> **框架锁定，视觉自由。**

> **保持“这页讲什么、按什么顺序讲”，重新设计“怎么讲得更成熟”。**

### Source Style Isolation｜源样式隔离（强制）

当 `source_mode = framework-locked-redesign` 时：

**必须继承：**

- 文案、数据、金额、百分比、日期、单位；
- 模块数量与模块顺序；
- 业务关系、CTA 角色、交互状态；
- 风险提示、数据来源与合规文本。

**默认不得继承为新页面规范：**

- 原 HTML 的 CSS Variable；
- 原 HTML 的 Typography 数值；
- 原 HTML 的文字色 / 金融涨跌色；
- 原 HTML 的 margin / padding；
- 原 HTML 的 radius / shadow；
- 原 HTML 的 Button / Card / Tag 基础样式；
- inline style 中的视觉值；
- 原页面 Hero / KV / 背景 / 图表装饰样式。

除非用户明确要求“沿用当前视觉”或指定某项视觉必须保留，否则：

```txt
DOM / Content / Framework 可以继承
Visual CSS 必须从当前 Foundation 重新建立
Source CSS ≠ Foundation Token
```

特别是金融语义值不得从 Source CSS 继承。例如原页面把负收益 / 回撤写成蓝色，新页面仍必须回到 Foundation 的 `foreground/fall`。

---

### B. `requirement-only`｜结构仍可重组时使用

适用于：

- PRD；
- Word / PDF / 内容文档 / 策略稿 / 营销文案稿；
- 低保真线框；
- 粗略需求稿；
- 业务方或 AI 加工过、但尚未确认其页面结构为正式框架的 HTML；
- 用户明确允许重新组织页面结构；
- 用户明确说“模块可以重新组合 / 调整顺序”。

此时：

> 输入只是 Requirement Source，不是 Framework Contract，也不是 Visual Reference。

只继承：

- 文案；
- 数据；
- 业务事实；
- 业务规则；
- 风险与合规；
- 真实业务关系；
- 必要交互与状态。

允许重新判断：

- 模块分组；
- 页面顺序；
- Hero / KV；
- 卡片架构；
- 数据表达；
- Section 组织；
- 页面节奏。

---

### C. `visual-continuation`｜明确沿用现有设计

仅当用户明确表达：

- “沿用当前样式”
- “保持这个布局”
- “基于现有设计优化”
- “参考现在这版继续”
- “只优化我指出的部分”

才进入：

```txt
source_mode = visual-continuation
```

此时当前已确认页面可成为：

- Locked Layout；
- Locked Component；
- Locked Transition；
- Locked Visual Direction。

后续只修改用户明确指出的区域。

---

## 14.1 Framework Isolation｜框架锁定下的视觉隔离

在 `framework-locked-redesign` 模式下，不能走：

```txt
输入 HTML
→ 改颜色 / 圆角 / CSS
→ 输出 HTML
```

也不能走：

```txt
输入 HTML
→ 打散业务框架
→ 重新发明页面结构
```

正确路径：

```txt
输入业务 HTML
↓
Framework Contract
↓
Module Semantic Mapping
↓
Page Visual Strategy
↓
Module-level Visual Recomposition
↓
新 HTML
↓
Framework / Content 回源核对
```

### Framework Contract 抽取

先锁定：

```txt
Page Goal
Module Order
Module Topics
Locked Copy
Locked Data
Business Relations
CTA / Interaction
Risk / Compliance
```

此阶段保留业务结构，但不继承原视觉代码。

### Module Semantic Mapping｜模块语义映射

逐模块判断：

- 这一模块的核心任务是什么？
- 是结论、解释、对比、趋势、构成、流程、配置、权益、服务还是风险？
- 哪些信息同级？
- 哪些信息需要视觉强调？
- 哪些信息适合文字、图表、Diagram、Icon 或 Illustration？
- 模块内部是否存在可以优化的视觉分组？

**模块边界与顺序锁定；模块内部的视觉组织允许重做。**

例如原业务 HTML：

```txt
Hero
↓
核心收益
↓
策略亮点
↓
配置方案
↓
陪伴服务
↓
适合谁
↓
团队介绍
↓
风险提示
```

输出仍必须保持：

```txt
Hero
↓
核心收益
↓
策略亮点
↓
配置方案
↓
陪伴服务
↓
适合谁
↓
团队介绍
↓
风险提示
```

但“策略亮点”模块内部可以从：

```txt
3 段文字
```

重新设计为：

```txt
核心数据
+ 关系图
+ 卖点列表
```

前提是原有内容、数据和业务含义全部保留。

---

## 14.2 Requirement Source Isolation｜结构可重组时的视觉隔离

仅当 `source_mode = requirement-only` 时，执行完整 Semantic Reconstruction：

```txt
输入 PRD / 原型
↓
Requirement Model
↓
Semantic Reconstruction
↓
Visual Recomposition
↓
新页面
↓
内容完整性核对
```

### Requirement Model｜无样式需求模型

抽取：

```txt
Page Goal
Module Topics
Locked Copy
Locked Data
Business Relations
Interaction / State
Risk / Compliance
```

此阶段不携带：

- 原 CSS；
- 原 Hero；
- 原卡片数量；
- 原 DOM / Grid / Flex；
- 原背景分区；
- 原图表类型；
- 原视觉层级。

### Semantic Reconstruction｜语义重建

仅在结构未锁定时，才允许重新判断：

- 模块是否并列；
- 是否存在流程 / 因果；
- 是否需要合并 / 拆分视觉主题；
- 页面阅读顺序；
- Section 分组；
- 页面 Pattern。

---

## 14.3 Visual Recomposition｜视觉重组

三种模式都可以重做视觉，但范围不同。

### `framework-locked-redesign`

可重做：

- Hero / KV；
- 背景；
- Transition；
- Title System；
- Card Visual System；
- Module Internal Layout；
- Data Visualization；
- Icon / Illustration；
- Emphasis；
- Rhythm。

不可重做：

- 业务模块顺序；
- 模块业务边界；
- 业务事实与逻辑。

### `requirement-only`

在不改变业务事实的前提下，可同时重组：

- 页面 IA；
- Section；
- 模块组合；
- 视觉结构。

### `visual-continuation`

只修改用户指定区域，其余保持。

---

## 14.4 Data Visualization Re-evaluation Gate｜数据可视化重判

即使 Framework 已锁定，只要某个模块内部存在数据，也必须重新判断最清晰的视觉表达。

必须判断：

1. 数据关系：趋势 / 比较 / 构成 / 阶段 / 现金流 / 配置 / 风险收益 / 信号；
2. 原表达是否适合移动端；
3. 是否应切换为折线、柱状、堆叠、环形、时间轴、区间图、配置图、矩阵或 Diagram；
4. 是否存在“本可以图形化却仍堆 KPI / 文本”的问题。

限制：

- 不得跨业务模块移动数据；
- 不得修改数值、比例、正负方向与数据口径；
- 图表表现遵循 `qieman-chart-design`。

---

## 14.5 Visual Maturity Gate｜成熟设计门槛

目标不是“与原型差得越多越好”，而是：

> **在业务框架正确的前提下，输出一份可进入设计评审的成熟页面。**

### `framework-locked-redesign`

以下维度中，应至少有 **4 项**体现明确的专业设计决策：

- Hero / KV 表达；
- Hero → 正文衔接；
- 页面背景与 Surface System；
- 一级标题体系；
- Card Visual System；
- 模块内部版式；
- 数据可视化形式；
- Icon / Illustration；
- 信息强调方式；
- 长页阅读节奏。

不算成熟设计：

- 只换品牌色；
- 只改圆角；
- 只改 shadow；
- 只统一字号；
- 只调 margin / padding；
- 原模块内部结构完全不变，只做 CSS 换肤。

### `requirement-only`

继续执行完整 Visual Divergence 要求，避免原型换皮。

### `visual-continuation`

不要求视觉差异，只要求局部修改准确且无回归。

---

## 14.6 Production Rule｜真实生产规则

业务团队日常提供的已确认 HTML，默认使用：

```txt
framework-locked-redesign
```

生产时必须保证：

- Locked Content 不动；
- Framework Contract 不动；
- 原 HTML 不是 Visual Template；
- 视觉系统重新建立；
- 模块内部表达按业务语义重新设计；
- 数据表达重新判断；
- 页面整体具有一致的背景、标题、卡片、间距与组件语言；
- 已确认版本继续使用 Regression Guard。

> **第一次根据已确认业务 HTML 生成 = 框架锁定下的视觉重设计。**

> **用户确认后的下一轮 = 稳定局部迭代。**


# 15. Generation Workflow｜标准生产工作流

`qieman-business-content-design` 是业务页面的主设计入口。

```txt
业务 HTML / PRD / 原型 / 文案 / 数据
        ↓
qieman-business-content-design
        ↓
自动判断 Source Mode
        ↓
锁定 Content / Framework
        ↓
自动判断 Page Goal 与业务语境
        ↓
建立整页 Visual Strategy
        ↓
按模块选择文字 / 图表 / Diagram / Icon / Illustration
        ↓
按需叠加 qieman-chart-design / 垂类 Skill / 视觉 Skill
        ↓
输出完整 HTML
        ↓
qieman-design-content-audit
```

页面内部执行顺序：

```txt
STEP 0 Foundation Preflight
       → 读取 Brand / Token / UI / Compliance Foundation
       → foundation_mode = required（Foundation 可用时）
       → 建立 Semantic Token / Typography / Spacing / Component 基线
↓
STEP 0.5 读取当前任务是否已有用户确认的 Locked Layout / Locked Component
↓
STEP 1 读取输入材料
↓
STEP 2 判断 source_mode

       已确认业务 HTML / 原型 / 内容框架固定
       → framework-locked-redesign

       PDF / Word / PRD / 内容稿 / 低保真 / AI 临时 HTML / 用户允许结构重组
       → requirement-only

       用户明确沿用当前视觉 / 只改局部
       → visual-continuation
↓
STEP 3 锁定 Locked Content
↓
STEP 4 若为 framework-locked-redesign
       → 建立 Framework Contract
       → 锁定 Module Order / Module Topics / Business Relations / CTA / Risk
       → 执行 Source Style Isolation
       → 丢弃原 HTML 视觉 CSS 作为规范来源

       若为 requirement-only
       → 建立无样式 Requirement Model
↓
STEP 5 识别 Page Goal / Primary Communication Goal
       - 营销转化
       - 产品解释
       - 策略解释
       - 投教阅读
       - 报告 / 诊断
       - 权益 / 活动
       - 服务 / 功能
       - 品牌传播
↓
STEP 6 建立整页 Visual Strategy
       - Hero 强弱
       - 页面视觉路线 / 氛围 / 节奏
       - 识别哪些模块需要真实数据可视化
       - 定量数据 → 调用当前 qieman-chart-design
       - 概念关系 → Business Content + Marketing Visual Diagram
       - 页面背景关系
       - Surface / Card System
       - Title System
       - 信息密度
       - transition_mode
       - Icon / Illustration 语言
↓
STEP 7 调用 qieman-ui-design Foundation Tokens
↓
STEP 8 模块级设计

       framework-locked-redesign
       → 保持模块顺序和边界
       → 重做模块内部表达

       requirement-only
       → 可重新组织 Section / IA

       visual-continuation
       → 只改指定区域
↓
STEP 9 数据模块执行 Data Visualization Re-evaluation
       → 遵循 qieman-chart-design
↓
STEP 10 按需叠加垂类 Skill
        - Insurance
        - VIP
        - IP
        - 其它专项
↓
STEP 11 按需调用 qieman-marketing-visual-design
        → Hero / KV / Background / Illustration
↓
STEP 12 生成完整移动端 HTML
↓
STEP 13 Foundation Final Gate（Blocking）
        → Color Semantic
        → Typography
        → Spacing
        → Radius / Shadow
        → Component State
        → Compliance
        → 发现违规先修 HTML，不允许带 warning 交付
↓
STEP 14 Visual Maturity Gate
↓
STEP 15 Framework / Content Fidelity Gate
↓
STEP 16 Regression Gate
↓
STEP 17 Mobile / Risk / Interaction 验收
```

### Foundation Final Gate｜最终基础规范门禁（Blocking）

最终 HTML 输出前，必须检查**实际生成结果**，而不是只检查设计意图。以下任一项失败，不得直接交付，必须先修改 HTML 再重新检查。

#### A. Color Semantic Gate

金融数据必须使用当前 Foundation Semantic Token：

```txt
rise / 正收益 / 上涨
→ foreground/rise
→ Light: #FA440C

fall / 负收益 / 下跌 / 回撤
→ foreground/fall
→ Light: #07AD8F
```

禁止：

- 使用品牌蓝表示负收益、回撤或下跌；
- 为营销氛围自定义第二套涨跌色；
- 用 Marketing Visual 色覆盖金融语义色；
- Source HTML 原有错误颜色继续进入新页面。

#### B. Typography Gate

- 正文、标题、数字、辅助信息遵循当前 Foundation Typography；
- 风险披露、费用、免责声明不得低于 Foundation 下限（当前 ≥ 11px）；
- 数据来源 / 日期优先使用 Foundation Caption 规则；
- 不得为了塞内容缩小字号；
- 同层级文字保持一致的字号、字重和行高。

#### C. Spacing Gate

- 页面边距、模块间距、卡片间距与卡片 padding 优先调用 Foundation Layout Token；
- 禁止把 Source CSS 的随机 margin / padding 当成新页面规范；
- 5px / 7px / 13px / 15px / 17px 等非体系 spacing，若不是图表几何或明确视觉例外，应回收到 Foundation Token。

#### D. Component Gate

Button / Card / Tag / Navigation / Feedback 等基础组件行为与状态优先继承 `qieman-ui-design-system`。Marketing / Business Skill 可以编排组件，但不得重新定义 Foundation 基础组件行为。

#### E. Token Override Gate

Marketing / Domain / Source Visual 不得覆盖 Foundation 已存在的：

- financial semantic color；
- text semantic color；
- typography baseline / legal minimum；
- spacing token；
- radius / shadow baseline；
- component state；
- compliance rule。

冲突时 Foundation 自动获胜。

> **Foundation Final Gate = blocking gate。发现违规：先修正 HTML，再输出；不得仅记录 warning 后继续交付。**

### Universal Mature Design Principle｜通用成熟设计原则

无论需求来自市场、顾问、内容、产品运营、保险、VIP 或 AI：

> **统一的是设计质量，不是页面模板。**

主 Skill 应自动判断：

- 页面需要强 Hero 还是弱 Hero；
- 背景应该连续还是明确分区；
- 是否需要白卡；
- 卡片是否统一；
- 哪些模块应数据化；
- 哪些模块应保持阅读型；
- 哪里需要视觉强化；
- 哪里应该克制。

禁止：

> 先判断“这是什么模板”，再套固定页面外观。

应该：

> 先理解“这页为什么存在、用户要理解什么”，再决定视觉表达。


# 16. Generation Checklist｜生成验收

## 16.1 Content

- [ ] 是否识别内容忠实度模式？
- [ ] 是否没有擅自改动关键文案？
- [ ] 数据、比例、日期、金额是否与输入一致？
- [ ] 是否没有虚构卖点或金融数据？

## 16.2 Page Type & IA

- [ ] 是否明确页面类型？
- [ ] 是否有一个主要沟通目标？
- [ ] 是否选择合适 Pattern，而非默认营销漏斗？
- [ ] 用户理解路径是否自然？
- [ ] 每个模块是否只承担清晰的信息任务？

## 16.3 Strategy Page

如为策略页：

- [ ] 是否讲清“是什么 / 为什么 / 怎么做”？
- [ ] 是否体现策略真正的机制，而非只堆收益数字？
- [ ] 有数据关系时是否优先使用图表？
- [ ] 有配置关系时是否使用 Diagram / 配置图？
- [ ] 信号型策略是否优先展示当前状态？
- [ ] 现金流型策略是否解释现金流来源？
- [ ] CTA 是否确有必要？

## 16.4 Hero

- [ ] Hero 是否匹配 Atmosphere / Information / Data 类型？
- [ ] 是否避免无效留白？
- [ ] 是否能在首屏快速理解页面主题？
- [ ] 插画是否真正服务业务语义？
- [ ] Data Hero 是否让数据优先于装饰？

## 16.5 Foundation Compliance

- [ ] 完整 Skill 环境可用时，是否先执行 Foundation Preflight？
- [ ] 是否未把 Source HTML 的 CSS Variable / inline style 当成 Foundation Token？
- [ ] 正收益 / 上涨是否为 `foreground/rise`（Light `#FA440C`）？
- [ ] 负收益 / 下跌 / 回撤是否为 `foreground/fall`（Light `#07AD8F`）？
- [ ] 风险 / 法律披露是否满足 Foundation 最低字号？
- [ ] 页面边距、卡片间距、模块间距是否来自 Foundation Spacing Token？
- [ ] Button / Card / Navigation 等基础组件是否继承 UI Design System？
- [ ] 是否通过 Blocking Foundation Final Gate 后才交付？

## 16.6 Visual

- [ ] 页面基础背景是否使用 qieman-ui-design 页面色，卡片是否保持白色体系？
- [ ] 页面左右安全边距、卡片间距、卡片内边距是否全部来自 spacing tokens？
- [ ] 同层级连续白卡间距是否统一为 16px，模块组之间是否统一为 24px？
- [ ] 同一组并列 KPI 是否保持相同字号、字重和视觉权重，没有出现一大两小？
- [ ] 固定吸底区域是否只有一个整行大按钮，没有左侧信息区、双按钮、半宽按钮或小胶囊样式？
- [ ] 如果输入为已确认业务 HTML，是否将其作为 Framework Contract + Requirement Source，而不是 Visual Template？
- [ ] 是否在不改业务框架的前提下，真正重建了视觉层级、模块内部版式和组件体系，而非只换色 / 圆角 / 间距？
- [ ] Source vs Output 是否能明显看出是重新设计后的两个视觉方案？
- [ ] 页面是否符合且慢克制、可信的品牌气质？
- [ ] 卡片是否避免过度嵌套？
- [ ] 视觉层级是否清楚？
- [ ] 同页 icon / illustration 是否风格统一？
- [ ] 是否避免低幼、电商促销感、暴富符号堆叠？


- [ ] 是否明确判断 `source_mode`？
- [ ] 已确认业务 HTML 是否进入 `framework-locked-redesign`？
- [ ] Framework Contract 中的模块数量、顺序、业务关系、CTA、风险内容是否保持？
- [ ] 是否做到“框架锁定，视觉自由”？
- [ ] 是否没有机械继承原 Hero、卡片视觉、图表形式和背景分区？
- [ ] `framework-locked-redesign` 是否至少在 4 个视觉维度体现明确设计决策？
- [ ] `requirement-only` 是否仅用于结构仍允许重组的材料？
- [ ] 是否避免“只换色 / 圆角 / 阴影 / 间距”的伪重设计？


- [ ] Hero / KV 与正文之间是否存在明确 Transition Zone，而不是直接硬切？
- [ ] `overlay-card` 模式下，Transition Zone 是否约 56–88px？
- [ ] 首张核心卡是否上移约 20–28px，真实压在过渡层上？
- [ ] 承接区是否避免“只有空白、没有结构作用”？
- [ ] 固定吸底 CTA 是否为 50px 高、`999px` 胶囊圆角、17/25 Regular？


- [ ] Requirement Source 中已有的产品卡 / 报价卡 / 权益卡 CTA 是否完整保留？
- [ ] 是否避免因为 Sticky CTA 存在而误删正文模块内按钮？
- [ ] Hero / KV 是否只在原需求明确存在 CTA 时才保留按钮，未擅自新增？

## 16.7 Data

- [ ] 金融涨跌是否为“涨红 #FA440C / 跌绿 #07AD8F”，且整页一致？
- [ ] 负收益、回撤是否没有误用品牌蓝？
- [ ] 如果输入 HTML 已有图表，是否重新判断过图表类型，而不是机械沿用？
- [ ] 是否把适合可视化的文字 / KPI 关系转成了更有效的图表、Diagram 或结构图？
- [ ] 图表类型是否匹配数据关系？
- [ ] 是否保持原始比例与正负方向？
- [ ] 图例、标签在移动端是否可读？
- [ ] 数据来源 / 时间 / 口径是否保留？

## 16.7 Assets

- [ ] 有品牌资产时是否优先复用了准确资产？
- [ ] 无品牌资产时是否正常进入 Portable Mode？
- [ ] 是否不存在失效本地路径？
- [ ] 是否没有破图 / 空 icon？
- [ ] 资源缺失是否没有阻塞任务？

## 16.8 Output

- [ ] 是否按用户要求输出正确格式？
- [ ] HTML 是否完整可运行？
- [ ] 是否无横向滚动？
- [ ] 关键交互是否可用？
- [ ] 即使交互失败，主体是否仍可阅读？

## 16.9 Compliance

- [ ] Footer / 风险提示是否保持原始内容与固定页面边距？
- [ ] 已确认正确的 Footer 是否没有因其它模块优化发生回归？
- [ ] 是否避免收益承诺？
- [ ] 是否保留风险提示？
- [ ] 活动规则是否完整？
- [ ] 是否没有通过视觉误导收益 / 风险？

## 16.10 Regression｜版本回归

- [ ] 本轮是否只修改了用户明确指出的目标模块？
- [ ] 已确认正确的背景、卡片、间距、图标、Footer、按钮是否保持不变？
- [ ] Hero 与首张卡之间是否没有过高空白？是否避免了独立编号拉高 section 高度？
- [ ] 是否明确选择了 `transition_mode`，且与页面业务语境一致？
- [ ] 保险页在未指定时是否优先使用 `soft-gradient`，而不是机械套用圆角大白卡？
- [ ] 已确认的顶部承接方式是否作为 Locked Transition 保持稳定？
- [ ] 是否避免“每张白卡都统一描边”导致的视觉噪音？
- [ ] 是否没有因为重写全局 CSS 导致新的错位或间距变化？
- [ ] 是否对比上一版检查过首屏、连续卡片、适合/不适合、Footer 等高风险区域？
- [ ] 是否没有出现“越优化越错误”的回归？

---

# 17. Quick Routing Guide｜快速选择

```txt
如果核心是“讲清投资策略”
→ Strategy
→ S1 理念 / S2 数据 / S3 配置 / S4 信号 / S5 现金流 / S6 长期计划

如果核心是“让用户参加活动”
→ Marketing → M1 Campaign

如果核心是“解释一个投资知识”
→ Education → E1

如果核心是“总结发生了什么”
→ Report → R1

如果核心是“告诉用户账户有什么问题”
→ Diagnosis → D1

如果核心是“介绍一个新功能”
→ Feature → F1

如果核心是“解释权益或顾问服务”
→ Benefit & Service → B1

如果核心是“告诉用户怎么操作”
→ Guide
```

---

# 18. Invocation Templates｜精简调用模板

业务方日常调用不需要重复写 spacing、CTA、KPI、transition、chart 等规则。

## 18.0 通用资料输入｜团队默认推荐

当输入可能是 PDF、Word、PRD、原型或已有 HTML 时，优先使用：

```txt
调用 qieman-business-content-design，
基于上传的需求资料重新设计为移动端 H5。
自动识别资料类型并采用对应的内容 / 框架锁定策略，不照搬已有视觉。
调用最新 qieman-marketing-visual-design 自主判断视觉路线与页面成熟度；
涉及真实定量数据可视化时，调用当前 qieman-chart-design。
不修改原业务数据、核心结论与合规内容，输出完整可预览移动端 HTML。
```

Skill 自动执行：Source Authenticity Gate → Source Mode → Foundation Preflight → Visual Routing → Chart Delegation → Domain Routing → Final Gate。

## 18.1 已确认业务 HTML｜默认推荐

```txt
调用 qieman-business-content-design，
根据附件重新设计业务页面。
内容、框架、模块顺序及业务逻辑保持不变，只重新设计视觉表达。
根据页面业务目标自动选择合适的视觉方式，输出完整移动端 HTML。
```

默认自动进入：

```txt
source_mode = framework-locked-redesign
```

自动执行：

- Locked Content；
- Framework Contract；
- Module Semantic Mapping；
- Page Goal 判断；
- Visual Strategy；
- qieman-ui-design；
- qieman-chart-design；
- transition_mode；
- Visual Maturity Gate；
- Sticky CTA Contract；
- Risk / Mobile / Regression Gate。

## 18.2 更短调用｜上下文明确时

```txt
调用 qieman-business-content-design，
根据附件重新设计。
内容和框架不变，视觉重做，输出 HTML。
```

若附件是业务 HTML，默认视为 Framework Contract。

## 18.3 市场 / 顾问 / 内容等业务团队

无需为不同团队准备不同主 Skill。

统一可使用：

```txt
调用 qieman-business-content-design，
根据附件重新设计业务页面。
保持需求内容与框架不变，
自动根据业务目标完成成熟视觉设计，
输出完整移动端 HTML。
```

主 Skill 自动判断业务语境与页面目标，并按需调用视觉 / 图表 / 垂类能力。

## 18.4 结构允许重组

仅当用户明确允许重新组织页面结构时：

```txt
调用 qieman-business-content-design，
根据附件重新设计页面。
内容和业务事实不变，页面结构可重新组织。
输出完整移动端 HTML。
```

此时：

```txt
source_mode = requirement-only
```

## 18.5 局部迭代

```txt
调用 qieman-business-content-design，
基于当前版本只优化我指出的部分，其余保持不变。
```

自动进入：

```txt
source_mode = visual-continuation
```

并执行：

- Locked Layout；
- Locked Component；
- Locked Transition；
- Regression Guard。

---

# 19. Invocation Interpretation｜调用语义

### 默认进入 `framework-locked-redesign`

当：

- 输入是顾问 / 市场 / 内容 / 产品运营等团队提供的需求 HTML；
- 用户说“内容不变”；
- 用户说“框架不变”；
- 用户说“模块顺序不变”；
- 用户说“只重新设计视觉”。

### 进入 `requirement-only`

当：

- 输入为 PDF / Word / PRD / 内容稿 / 粗线框 / 未确认结构；
- 输入是 AI 加工 HTML / 临时 demo，但用户没有确认其结构是正式框架；
- 用户明确说可以调整模块顺序；
- 用户明确要求重新组织信息架构。

### 进入 `visual-continuation`

当：

- “沿用当前样式”
- “保持当前布局”
- “只优化这里”
- “其余保持不变”
- “基于现在这版继续”

**不要要求业务方理解这些模式名称。Skill 自动判断。**


# 20. Design Decision Priority｜冲突时的优先级

当规则之间发生冲突时，按以下顺序判断：

```txt
1. 用户明确指令
2. 原始业务事实 / 数据 / 合规要求
3. Locked Content / 已确认 Locked Component
4. 用户已确认的 Locked Layout / Locked Transition / Regression Guard
5. source_mode / Framework Contract / Requirement Source Isolation
6. Content Fidelity
7. 信息理解与业务关系
8. Page Type / Pattern / transition_mode
9. qieman-ui-design / qieman-chart-design
10. Visual Divergence Gate
11. 视觉完整度
12. 素材复用
13. 装饰效果
```

其中：

> **素材复用永远不能高于语义准确性与页面理解。**

> **视觉氛围永远不能高于金融事实与数据完整性。**

> **模板完整性永远不能高于真实业务需求。**

