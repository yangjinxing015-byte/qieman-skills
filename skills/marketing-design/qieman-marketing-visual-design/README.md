# qieman-marketing-visual-design

且慢 `marketing-design` 应用线的视觉成熟度与营销视觉能力 Skill。

当前版本：**Stable Snapshot · 2026-09-28**  
状态：**Stable / Locked Baseline**

---

## 定位

它不是 Foundation，也不是完整业务页面母 Skill。

```text
Foundation
  ↓
qieman-business-content-design
  ↓
qieman-marketing-visual-design
  + Domain Skills
  ↓
Final HTML
```

### 负责

- Visual Foundation
- Visual Routing
- Hero / KV
- Illustration / Asset Direction
- Composition
- Material / Lighting / Color Depth
- Visual Density
- Hero → Content Transition
- Anti-Childish / Anti-AI Draft
- Regression Lock

### 不负责

- 改业务文案
- 改真实数据
- 改模块顺序
- 改 CTA 行为
- 重定义 Foundation Token / UI Component
- 改金融合规规则

---

## Foundation 关系

本 Skill 单向继承：

```text
qieman-brand-guidelines
qieman-design-token-system
qieman-ui-design-system
qieman-financial-compliance-guidelines
```

原则：

> **继承 Foundation，不修改 Foundation。**

---

## 文件结构

```text
qieman-marketing-visual-design/
├── assets/
│   ├── hero/
│   ├── illustration/
│   ├── background/
│   ├── decorative/
│   └── examples/
├── references/
│   ├── hero/
│   ├── landscape/
│   └── examples/
├── SKILL.md
├── VALIDATION.md
└── README.md
```


## Assets / References 入口

### `assets/`

放置**可被页面实际消费**的营销视觉资产，例如：

- Hero / KV 视觉资产
- 营销插画
- 背景图
- 装饰 SVG / PNG / WebP
- 已确认可复用的视觉资产

原则：

- 资产必须服务于当前页面的 Theme Routing；
- 不把资产目录当作固定模板库；
- 资产可复用，但页面构图与色彩仍需根据当前业务重新路由；
- 品牌基础 Logo / Token / 通用品牌真源继续引用 Foundation，不在本 Skill 重复保存；
- 保险 / VIP / IP 等垂类专属资产优先由对应 Domain Skill 提供。

### `references/`

放置**只用于理解视觉方向**的参考资料，例如：

- Hero 构图参考
- 风景氛围参考
- 视觉成熟度案例
- 竞品 / 灵感截图
- Good / Bad case

原则：

> `references` 用于学习方向，不代表可直接照搬或嵌入最终页面。

### Asset Ownership

```text
Foundation 品牌公共资产
→ foundation/*/assets

Marketing 通用营销视觉资产
→ qieman-marketing-visual-design/assets

Insurance / VIP / IP 专项资产
→ 对应 Domain Skill / assets
```

> 继承公共真源，不复制；专项资产跟随所属 Skill，不跨目录重复维护。

---

### `SKILL.md`

正式执行规则。

内部结构：

```text
Foundation Inheritance
→ Responsibility Boundary
→ Source of Truth
→ Visual Foundation
→ Visual Routing
→ Hero / KV
→ Illustration & Asset
→ Composition
→ Color / Material / Lighting
→ Hero → Content Handoff
→ Anti-pattern
→ Regression Lock
→ Domain Handoff
→ HTML Contract
→ Final QA
```

### `VALIDATION.md`

用于持续回归验证，不是模板。

重点验证：

- Foundation Compatibility
- Visual Routing
- Hero Maturity
- Landscape Illustration
- Asset Quality
- Transition
- Regression Lock

---


## 2026-09-28 Stable Baseline

本次稳定锁定已包含：

- Visual Maturity Baseline
- Theme Color Routing
- Page Color Continuity（仅约束页内，不跨页面复用固定色板）
- Hero Background Continuity
- Asset Edge Feathering
- Landscape Atmosphere & Focused Composition
- Semantic Clarity
- Atmosphere Strength
- Visual Asset Routing
- HTML Integration Gate
- Hero Compactness
- De-homogenization
- Final Blocking Gate

已验证：

- `中西合璧`：主题色自适应、聚焦构图、Hero 连续背景、页内色调统一通过
- `风和日丽`：风景氛围、视觉聚焦、少元素不分散作为当前验证基线

原则：

> 后续迭代请从本版本复制新分支继续修改，不直接覆盖该稳定基线。

---

## V1.13 重点变化


### 0. 重新约束 Visual Maturity

V1.13 不改变 Visual Routing 架构，重点把“成熟度”从软判断升级为 **Blocking Gate**。

新增：

- Theme Presence
- Visual Weight
- Color Atmosphere
- Focus & Contrast
- Spatial Depth
- Craft Quality
- Page Continuity
- Mobile Presence
- Atmosphere Strength by Scene
- Anti-Weak Hero

重点解决：

> **结构正确、内容完整，但 Hero 太浅、太弱、像普通内容页或 AI 初稿。**

同时明确：

> **Clean ≠ Mature。浅色方案可以成立，但必须用主体、层次、对比或材质补足视觉重量。**

### 1. 不再继续堆 Gate

旧版本大量规则按迭代时间追加，存在职责重复和查找成本。

V1.12 改为按设计决策流程组织。

### 2. 增加 Visual Routing

正式支持：

```text
Abstract Financial
Landscape Illustration
Human / Service
Data-led Visual
Product / Object
IP-led Visual
```

其中：

> **Abstract Financial 不再作为金融页面默认 Hero。**

### 3. 增加 Landscape Illustration

策略、长期投资、稳健、陪伴、进阶等语义，可以使用成熟简洁的：

- 高山
- 山脊
- 攀登
- 路径
- 晨光
- 云层
- 湖面
- 远景
- 地平线

但不把这些元素固化成策略页模板。

### 4. Foundation Compatibility Contract

明确：

- 不复制 Foundation；
- 不覆盖 Foundation；
- 不修改 Foundation；
- 只补充 Marketing Visual 能力。

### 5. Hero 成熟度继续保持高优先级

核心：

> **减少元素数量，不减少视觉完成度。**

> **Visual Simplification ≠ Asset Quality Reduction.**

> **功能 Icon 不承担品牌级 Hero。**

---

## 当前验证状态

V1.13 暂不标记 Stable。

建议继续用以下类型回归：

1. 活动营销页
2. 策略介绍页
3. 保险产品页
4. 顾问 / 服务页
5. 内容 / 报告页

全部稳定后再冻结。
