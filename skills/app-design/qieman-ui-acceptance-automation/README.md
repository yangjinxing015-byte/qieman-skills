# 且慢 UI 自动走查 Skill（Figma ↔ 现有测试环境）

**Skill 名称：** `qieman-ui-acceptance-automation`  
**版本：** `1.0-integrated`  
**定位：** 在现有 UI 验收流程中内置上一版 `qieman-figma-frontend-mapper`，自动完成 Frame-ID 提取、测试 URL/状态探索、自动候选映射、视觉与交互检测、P0–P3 分级、重复问题整理、HTML 报告。

> 正式走查报告只有一份模板：`templates/ui-acceptance-report.html`（AI UI 验收工作台 V1.1）。脚本只替换 `{{REPORT_JSON}}`。禁止手写 HTML。

## 1. 五段结构（一个 Skill）

| 阶段 | 模块 | 产物 |
|---|---|---|
| 1. Figma Frame 扫描与页面映射 | Agent A 自动找前端真实 URL/状态；Agent B 抽 Figma Frame ID；Agent C 多对一候选映射 | `frontend-inventory.json`, `figma-frames.json`, `figma-url-mapping.csv/json` |
| 2. 视觉与交互问题检测 | V01–V10 参数与 Token；I01–I10 看过程不只看结果；D01–D06 仅在要求支持暗黑时必测；R01–R06 按设计断点 | `acceptance-captures.json`, 仅实现稿标注截图 |
| 3. 问题处理 | 同一根因合并并保留发生位置；P0–P3 按发布门槛分级；还原度扣分；待确认不扣分 | `issues.json`, `issues.csv` |
| 4. 读取报告模板并生成走查报告 | 按 `templates/ui-acceptance-report.html` 占位符填充 | `ui-acceptance-report.html`, `summary-acceptance.json` |
| 5. 企业微信签单 | 4A 齐备后发给设计师；通过则归档，退回才生成修复单发给前端 | `wecom-flow.json`, `fix-order.json` |

### 依赖 / 规则读取

必须读 `SKILL.md`。本包的实际生效规则在：

```text
references/
  00-execution-and-inputs.md
  01-ui-visual-rules.md
  02-interaction-logic-rules.md
  03-dark-mode-rules.md
  04-responsive-rules.md
  05-issue-priority-and-dedup.md
  06-design-tokens-qieman-ui-design.md
  07-report-contract.md
  08-wecom-signoff-flow.md
rules/
  design-tokens-qieman-ui-design.json
  visual-tolerance.json
  known-issues.json
  interaction-spec.example.json
  wecom-roles.example.json
templates/
  ui-acceptance-report.html
```

## 2. 首次安装

支持 macOS / Linux、Cursor Terminal、Codex 等具有 Python 终端与测试环境网络的 Agent：

```bash
cd qieman-ui-acceptance-automation
sh setup.sh
cp .env.example .env
cp config.example.json config.json
```

编辑 `.env`：填入 `FIGMA_TOKEN`（只读文件权限）；可配置 `TEST_USERNAME`, `TEST_PASSWORD`，不得使用真实资金账户。默认 `matching.use_ai=false`，**没有向外部 AI 服务发送内部截图**。如要启用截图 AI 复核，需要在安全审批后自行设置 API KEY 与 `matching.use_ai=true`。

编辑 `config.json`：

1. `figma_urls`：真实 Figma 文件 URL。一个文件可自动提取几十个顶层 Frame。
2. `frontend.entry_urls`：仅需求在 QA/test 环境的一个或几个入口，不需要手工给出每个子页面 URL。
3. `frontend.allowed_origins`：必须指定允许探索的测试环境域名/端口；`include_path_prefixes` 只允许当前需求范围。
4. `frontend.repo_path`：可选现有前端代码仓库路径，能发现额外静态路由候选；所有候选仍需浏览器验证。
5. `frontend.storage_state` 或 `frontend.login`：专用已授权测试态。没有权限的页面会进入报告覆盖缺口。
6. `acceptance.viewport_profiles`：按产品支持范围和设计断点填写。建议宽度见 `references/04-responsive-rules.md`。`acceptance.themes`：仅当暗黑被要求支持时填写 `dark`；不明确时标待确认，不记缺陷。
7. `acceptance.report_template`：默认 `templates/ui-acceptance-report.html`。替换时必须保留 `{{REPORT_TITLE}}` / `{{REPORT_JSON}}` 和 V1.1 工作台结构。

## 3. 一键执行

```bash
./run.sh config.json
```

亦可给 Cursor/Agent 下达调用话术：

> 调用 `qieman-ui-acceptance-automation`。读取所有 references 和 rules，基于 `config.json` 自动扫描本需求的 Figma Frames 与已开发测试页面，建立 Frame ↔ URL/状态映射。视觉走查必须调用 Figma MCP，按 V01–V10 以 Figma 属性值与对应 Token 完全一致为通过条件。只核样式，不把设计稿假数据/占位图与实现真实文案、真实图片的差异记为问题。设计稿截图只做报告展示且不做任何标注。截图像似和 ±2px 都不能放行。安全回放交互并执行暗黑、响应式走查；对设计参数偏差按影响自动划分 P0-P3 并去重。读取 `templates/ui-acceptance-report.html` 输出 `ui-acceptance-report.html` 和结构化问题清单。禁止修改业务代码、虚构 URL 和 ID，不得将低置信度当已验收。完成后给出覆盖率、失败/待复核数和报告路径。

## 4. 离线演示（不需授权）

```bash
./run.sh examples/config.demo.json --demo
```

此模式读取自带的 3 个演示 Figma Frame 和 3 个前端状态 Fixture，**不会测试真实页面上的交互/暗黑/响应式**。演示报告在 `output/demo/ui-acceptance-report.html`，这不是对真实业务的验收结果。

## 5. 分阶段执行（便于断点重试）

```bash
./run.sh config.json --step figma
./run.sh config.json --step frontend
./run.sh config.json --step match
./run.sh config.json --step audit
```

`all` 会重新采集所有数据；`audit` 会读取已有映射清单而不重复采集。任务重试可复用已有截图和清单。`--step figma` / `--step frontend` 会复用另一方的 inventory 继续映射。

## 6. 一次运行的结果目录

```text
output/<task>/
  figma-frames.json
  frontend-inventory.json
  figma-url-mapping.csv
  figma-url-mapping.json
  report.html                        # 原 mapper 映射预览报告
  acceptance-captures.json          # 光暗/多视口截图元数据
  issues.csv
  issues.json
  summary-acceptance.json
  ui-acceptance-report.html         # 正式集成走查报告
  screenshots/
    figma/
    frontend/
    acceptance/
    annotations/
```

## 7. 报告必须按模板生成

官方模板是 `templates/ui-acceptance-report.html`。只替换 `{{REPORT_TITLE}}` 和 `{{REPORT_JSON}}`，侧栏、摘要下的基础项目信息、门禁、抽屉等结构不能改。`meta` 需填写项目名称、设计稿链接、研发测试链接、验收平台、验收人员、验收日期。

流水线会自动渲染。Agent 用 Figma MCP 走查时：

```bash
# 先把 pages / issues / meta 写成 output/<task>/report-data.json
python3 scripts/render_report.py --data-dir output/<task>
```

数据字段见 `references/07-report-contract.md`，夹具见 `examples/report-data.demo.json`。不要再写 `AI_UI走查验收报告_*.html`。

## 8. 可靠性范围

- 浏览器模拟的 `color_scheme=dark` 不等于完成暗黑验收。暗黑只在产品或设计规范要求支持时必测；不明确时标「待确认」。iOS、Android 需另接设备自动化。
- 视觉结论来自 Figma MCP 读到的原文件设计参数和对应 Token。截图像素差不能单独产生 P0/P1，也不能把参数不一致放行。只比较相同尺寸、状态、滚动位置。假数据、占位图与真实文案、真实图片的差异必须忽略。
- 只读式 URL 探索无法凭空得到未暴露路由/需专用测试数据的隐藏页面。若系统路由多，建议配置源码 `repo_path` 和授权 QA fixtures。
- 页面功能“能点”不意味着交互通过。I01–I10 同时检查结果和操作过程。设计要求滚动选择、实现只能逐个点击时，一般记 P2，阻断核心业务则升为 P1。
- 可在 `rules/known-issues.json` 登记历史遗留问题，自动消除重复新增统计，但仍保留证据与展示。
- 如果 `figma-url-mapping` 未置信足够，按未验证处理，不自动通过发布门禁。

## 9. 测试

```bash
python3 -m unittest discover -s tests -v
```

可检查目录结构、映射示例、像素标注、已知问题去重和报告模板渲染；真实 Figma/QA 端到端依赖你们凭证和网络，离线测试不能代替。
