---
name: qieman-ui-acceptance-automation
description: 对照 Figma 原文件自动验收已开发的且慢界面。视觉按 V01–V10，只核样式还原、不核文案和图片内容；以 Figma 属性值与对应 Token 完全一致为通过条件。交互按 I01–I10，结果正确或按钮能点不等于通过。暗黑按 D01–D06，仅在要求支持时必测。响应式按 R01–R06 和设计断点。设计稿截图不得标注。报告生成后按企业微信签单路径发给设计师，确认退回后再把修复单发给前端。用于验收已有 App/H5/Web，不用于生成新界面。
---

# qieman-ui-acceptance-automation

## 名称与定位

**且慢 UI 智能走查自动化 Skill**（单个母 Skill；原 `qieman-figma-frontend-mapper` 已合并为内部采集与映射引擎）。

**任务边界：** 针对**已经开发完成**的测试环境页面与已有 Figma 文件执行自动发现、映射、审查及报告。禁止生成新页面、擅自修改业务代码、发起交易或将低置信度匹配伪装为“已验收”。

## 激活条件

当用户要求“UI 自动走查 / 设计还原验收 / Figma Frame 与前端 URL 自动映射 / 视觉交互检测 / 暗黑模式和响应式验收 / 生成 UI 走查报告 / 把走查报告发到企业微信 / 设计师签单 / 生成修复单”时调用。

## 规则读取顺序（强制）

1. 阅读 `references/00-execution-and-inputs.md`（输入边界与执行条件）。
2. 阅读 `references/01-ui-visual-rules.md`（先读「UI 设计走查」角色和「只看样式，不看内容」）、`references/02-interaction-logic-rules.md`。
3. 阅读 `references/03-dark-mode-rules.md`、`references/04-responsive-rules.md`。
4. 阅读 `references/05-issue-priority-and-dedup.md`、`rules/visual-tolerance.json`。
5. 阅读 `references/06-design-tokens-qieman-ui-design.md` 及 `rules/design-tokens-qieman-ui-design.json`。
6. 阅读 `references/07-report-contract.md`。报告只能由 `templates/ui-acceptance-report.html` 渲染。
7. 阅读 `references/08-wecom-signoff-flow.md`。报告生成后才进入企微签单，不在走查完成前发修复单。
8. 运行 `scripts/run.py`，或在 Agent 走查后只写 `report-data.json` 再运行 `scripts/render_report.py`。禁止手写或改写 HTML。需要外发时再运行 `scripts/wecom_flow.py`。

说明：V01–V10 的参数容差是 0，不使用 ±2px 放行。UI Token 所引具体色值只在 Figma 节点引用同名 Token 时作为取值对照。

## 五步执行工作流

### 1. Figma Frame 扫描与页面映射

- **Agent A 自动获取前端 URL：** 限定需求测试环境域名与路径；可读取 `frontend.repo_path` 的路由声明，通过 Playwright 扫描已部署 URL、导航链接、Tab、弹窗、展开项等安全状态；记录 URL、状态、动作回放路径、截图及失败原因。**同 URL 的多个状态是独立验收对象**。
- **Agent B 自动获取 Figma Frame：** 利用 Figma REST API 读取真实 File Key / 节点树 / Frame ID / 截图 / 文案，按 top-level/all 规则过滤；不编造 ID。链接带 `node-id` 时只取该节点范围内的画面：画布、分区、分组导出其直接摆放的每一张画面（`FRAME`、`INSTANCE`、`COMPONENT` 各一张完整边界图）；链接指向单张画面时只导出该画面，不导出内部图层。某一张导出失败就留空，不用其他画面或局部图层代替。
- **Agent C 自动映射：** 文本、页面标题、截图的相似性评分（可选经过批准的多模态核验）；保留多对一关系、候选及未匹配项。`auto_matched` 表示算法候选，不代表设计已确认；`needs_review` 不进入自动通过门禁。
- 引擎来源：`engines/mapper/scripts/`（由原 `qieman-figma-frontend-mapper` 合并，不需要再安装第二个 Skill）。

### 2. 视觉与交互问题检测

- **视觉基准（强制）**：通过条件是 Figma 属性值与对应 Design Token 完全一致。细则是 `references/01-ui-visual-rules.md` 的 V01–V10。Agent **必须调用 Figma MCP** 读取原文件节点的设计参数与 Design Token。优先用设计参数、CSS 计算值或原生控件属性校验。截图用于检查布局、图形和实际呈现，也放入报告；设计稿截图**不得标注**。截图看起来相似仍要报参数不一致。未调用 Figma MCP 读取该 Frame 时，该画面视觉验收记为 `not_covered`，不得判通过。
- **必须核对**：按 [01-ui-visual-rules.md](references/01-ui-visual-rules.md) §3.2 走查颜色、字体、间距、圆角、布局、层级、图标。对应 V01–V10。图标不核图形内容，只核大小、线宽、颜色。
- **判定**：只看样式，不看内容。假数据、占位图与真实文案、真实图片的差异必须忽略。不允许 AI 自行调整、替换或简化设计样式。确认偏差再按 [05-issue-priority-and-dedup.md](references/05-issue-priority-and-dedup.md) 记 高/中/低（计分 P1/P2/P3）。只写确认存在的偏差，不写检查通过的维度。比对相同尺寸、相同状态、相同滚动位置。有规范/Token 时对照并写违反哪条。屏幕照片适当放宽颜色精度。只有经确认的新设计稿或新 Token 能成为新基准。
- **交互**：按 `references/02-interaction-logic-rules.md` 的 I01–I10 核对结果和操作过程。最终数据正确或按钮能点，不等于交互通过。设计要求滚动选择、实现只能逐个点击时记问题，一般 P2，阻断核心业务则升为 P1。只重放安全动作，不得自动点击交易、授权、删除和提交。
- **暗黑模式**：按 `references/03-dark-mode-rules.md` 的 D01–D06。只有产品或设计规范要求支持时才必测。是否支持不明确时标「待确认」，不主观记缺陷。暗色还原以对应暗色稿和 Dark Token 为准，不用浅色稿，也不允许简单反色代替指定资源。
- **响应式**：按 `references/04-responsive-rules.md` 的 R01–R06，以及产品支持范围和设计断点。建议宽度：App/H5 为 320、375、393、430；平板为 768、1024；PC 为 1024、1280、1440、1920。不支持的设备不计入必测。**本包覆盖浏览器 Web/H5；原生 iOS/Android 未接设备自动化时标记 `not_covered`。**

### 3. 问题标注、去重、P0-P3 优先级

- 按 `references/05-issue-priority-and-dedup.md` 标注。每条问题写：严重程度（高/中/低）、位置描述、问题维度、设计稿表现、实现表现、修改建议。对应字段 `priority` / `loc` / `type` / `expected` / `actual` / `fix`。
- 同一偏差多处出现（如所有卡片圆角都不对）合并为一条，注明「全局性问题」。表现相同但要分别修复的，计为不同问题。
- 高→P1（一眼能感知：颜色明显偏差、布局错乱、元素缺失）。中→P2（仔细看才发现：间距差几像素、字号差 1–2pt）。低→P3（细微：圆角差 1–2px、色值微调）。整页或核心组件完全偏离仍用 P0。
- 还原度 = max(0, 100 − 30×P0 − 15×P1 − 5×P2 − 1×P3)。只扣本批次、本范围内、去重后仍未修复的有效问题。待确认单独统计。通过必须同时满足：有效未修复问题 0–4 个、全部为 P3、评分 ≥ 92、必测项已覆盖且没有未结案的阻断性待确认。先看覆盖，再看等级和数量，最后看分数。

### 4. 生成 UI 走查报告

- 只允许用官方模板 `templates/ui-acceptance-report.html`。流水线走 `scripts/run.py`；Figma MCP 人工走查则把页面和问题写入 `report-data.json`，再运行 `scripts/render_report.py --data-dir output/<task>`。
- **禁止**手写 `AI_UI走查验收报告_*.html`、禁止重做侧栏/门禁/抽屉、禁止用简版表格页顶替。模板只替换 `{{REPORT_TITLE}}` 和 `{{REPORT_JSON}}`。
- 输出必须是「AI UI 验收工作台」：摘要、门禁、分布、页面清单、修复、方法、签收、问题抽屉。设计稿图片只做并排展示，不画框、编号、热区、箭头或文字。问题框和编号只画在实现稿上；抽屉「问题清单」只记当前页标注，序号与本页钉号一致。案例见 `examples/report-annotation-case.md`。
- 产物：`ui-acceptance-report.html` + `report-data.json` + `issues.json` + `issues.csv` + `summary-acceptance.json`。

> 📖 数据字段与占位符见 [07-report-contract.md](references/07-report-contract.md)，脚本用法见 [scripts.md](references/scripts.md#render_reportpy)。

### 5. 企业微信签单与修复单

- 按 `references/08-wecom-signoff-flow.md`。发给签单确认人只要求设计师已填写。前端负责人在退回并生成修复单时才必填，测试和产品可后补。
- 报告生成后，只把报告链接和摘要发给签单确认人。设计师确认通过：通知验收群并归档。设计师退回：才生成 P0–P3 修复单，发给项目前端负责人。
- 待确认问题不进修复单。前端修完并回写后重新走查，再发给设计师。超过 `max_rounds` 停止。技能不能代替设计师点通过。

## 准备与运行

```bash
sh setup.sh
cp .env.example .env
cp config.example.json config.json
# 配置入口 URL、Figma 文件链接、授权、需求路径边界
./run.sh config.json
```

离线演示（使用模拟数据；不访问真实 Figma / QA）：

```bash
./run.sh examples/config.demo.json --demo
```

单独阶段调试：

```bash
./run.sh config.json --step figma
./run.sh config.json --step frontend
./run.sh config.json --step match
./run.sh config.json --step audit
```

Agent 用 Figma MCP 走查、流水线跑不起来时，只写 `output/<task>/report-data.json`，再渲染模板：

```bash
python3 scripts/render_report.py --data-dir output/<task>
```

## 交付门禁（重要）

- 没有 Figma Token / QA 登录态，不可宣称真实扫描完成。
- 页面动态路由可能依赖专用测试数据；浏览器无法访问或无法推断的内容必须列为 coverage gap。
- 交互按 I01–I10 同时看结果和操作过程。没有 Figma Prototype、PRD 或状态规则时，只能验证动作可复现和显著异常，不能断言全部交互语义正确，也不能因为按钮能点就判通过。
- P0 和 P1 发布前必须修复。验收通过还要求 P2 为 0、有效未修复问题为 0–4 个且全部是 P3、还原度 ≥ 92，并且必测项没有未覆盖或未结案的阻断性待确认。分数达标但不能代替覆盖和等级检查。
- UI 视觉以 Figma MCP 读到的原文件设计参数和对应 Token 完全一致为通过条件。没有读到对应状态、主题、宽度的节点参数时，该画面不得判视觉通过。截图像似、±2px 和颜色通道容差都不能放行。只有经确认的新设计稿或新 Token 能更换基准。
- Token、内部截图和测试凭证不得泄露给未经批准的外部模型服务；`matching.use_ai=false` 默认为离线规则匹配。
- 走查报告必须是 `templates/ui-acceptance-report.html` 渲染出的 V1.1 工作台。缺模板、改壳子或手写 HTML 都视为未交付。

## 详细说明

见 `README.md`、`references/00-execution-and-inputs.md`、`references/07-report-contract.md`。
