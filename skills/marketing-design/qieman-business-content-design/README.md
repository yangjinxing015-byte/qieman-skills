# qieman-business-content-design

且慢通用业务内容设计 Skill。

## V10.1 Source-Aware + Chart Delegation

本版本面向真实生产流程：输入可能是 PDF / Word / PRD / 原型 / 已确认业务 HTML / AI 加工 HTML。

Skill 不再按文件格式机械判断，而是先识别输入身份：

```text
需求资料
↓
Source Authenticity Gate
↓
自动判断 requirement-only / framework-locked-redesign / visual-continuation
↓
Foundation Preflight
↓
Business Content + Marketing Visual
↓
命中真实定量数据 → qieman-chart-design
↓
Domain Skill（按需）
↓
Final Gate
↓
输出成熟移动端 HTML
```

## 默认 Source Mode

### `framework-locked-redesign`
用于已确认业务 HTML。

锁定：
- 文案
- 数据
- 模块数量
- 模块顺序
- 业务关系
- CTA
- 交互
- 风险 / 合规

允许重做：
- Hero / KV
- 页面背景
- Hero → 正文承接
- 标题体系
- 卡片视觉系统
- 模块内部排版
- 数据可视化
- Icon / Illustration
- 信息层级
- spacing / radius / shadow

核心：

> **框架锁定，视觉自由。**

### `requirement-only`
用于 PDF / Word / PRD / 内容稿 / 粗线框 / 未确认结构，以及仅用于承载业务需求的 AI 加工 HTML。

此模式锁定业务事实、数据、结论与合规内容，但允许重建页面 IA、模块组织与可视化表达。

### `visual-continuation`
用于用户已经确认设计后，只做局部迭代。

## 数据可视化路由

- 收益、回撤、时间序列、比例、比较、分布、相关性等真实定量数据 → 优先调用 `qieman-chart-design`；
- 杠铃策略、业务关系、概念模型、机制示意 → 由 Business Content + Marketing Visual 负责；
- 只有静态图、没有原始序列时，不推测重绘。可保留原图作为数据证据，或提示补充原始数据。

## 通用成熟设计目标

这个 Skill 不针对某一种模板。

无论需求来自：

- 顾问
- 市场
- 内容
- 产品运营
- 保险
- VIP
- AI / 开放平台

都应自动判断：

- 页面目标
- Hero 强弱
- 信息密度
- 页面背景关系
- 标题体系
- 卡片系统
- 数据可视化
- 插画 / Icon 需求
- transition_mode
- CTA 与风险说明

统一的是**设计质量**，不是页面长相。

## 基础依赖

- `qieman-ui-design`：基础 UI Token / Component
- `qieman-chart-design`：数据可视化
- `qieman-marketing-visual-design`：Hero / KV / Background / Illustration
- `qieman-insurance-design`：保险专项
- `qieman-vip-design`：高净值专项
- `qieman-design-content-audit`：最终验收

## 稳定规则继续保留

- 页面背景 `#F9FAFB`
- 同级白卡间距 16px
- 模块组间距 24px
- 涨红 `#FA440C`
- 跌 / 回撤绿 `#07AD8F`
- 同级 KPI 等权
- Sticky CTA：50px / 999px / 17px Regular
- In-flow CTA 与 Sticky CTA 可以同时存在
- Hero 不擅自新增 CTA
- `overlay-card / soft-gradient / flat-spacing`
- Regression Guard
- Risk / Footer Locked Content

## 推荐调用

```text
调用 qieman-business-content-design，
基于上传的需求资料重新设计为移动端 H5。
自动识别资料类型并采用对应的内容 / 框架锁定策略，不照搬已有视觉。
调用最新 qieman-marketing-visual-design 自主判断视觉路线与页面成熟度；
涉及真实定量数据可视化时，调用当前 qieman-chart-design。
不修改原业务数据、核心结论与合规内容，输出完整可预览移动端 HTML。
```

已确认业务 HTML 且框架必须保持时，可明确补充：

```text
内容、框架、模块顺序及业务逻辑保持不变，只重新设计视觉表达。
```
