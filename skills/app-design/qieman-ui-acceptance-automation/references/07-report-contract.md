# UI 走查报告模板规则

本文档定义报告结构和渲染契约。操作步骤见对应 workflow；脚本用法见 [scripts.md](./scripts.md)。

## 1. 业务规则

1. 正式报告只能从 `templates/ui-acceptance-report.html` 渲染，默认也可由 `acceptance.report_template` 指向同一结构的模板。
2. 模板只允许替换 `{{REPORT_TITLE}}` 和 `{{REPORT_JSON}}`。CSS、侧栏、摘要、基础项目信息、门禁、分布、页面清单、修复、方法、签收、抽屉都必须保留。
3. **禁止**手写、重设计或局部拼一份新 HTML。流水线跑不通时，只写 `report-data.json`（或 `pages.json` + `issues.json`），再运行 `scripts/render_report.py`。
4. 设计稿截图只做并排展示，不画框、编号、热区、箭头或文字。问题框和编号只画在实现稿上。案例见 `examples/report-annotation-case.md`。
5. 问题抽屉的「问题清单」只列出当前对照页的标注问题。序号从 1 起按本页编号，与实现稿钉号、选中标签「#n 标题」一致。禁止把全站问题混编成一套全局序号。左右切换只在当前页内移动；从分布或门禁点进某条问题时，清单仍切到该问题所在页。
6. HTML 字段全部转义；截图路径只引用输出目录内的相对文件，报告可离线打开。
7. 除 HTML 外必须输出 `report-data.json`、`issues.json`、`issues.csv`、`summary-acceptance.json`。
8. 还原度 = max(0, 100 − 30×P0 − 15×P1 − 5×P2 − 1×P3)。只统计本批次去重后的有效未修复问题。待确认不扣分。通过条件见 `references/05-issue-priority-and-dedup.md`。

## 2. 输入输出规范

### 2.1 占位符

| 占位符 | 说明 |
|--------|------|
| `{{REPORT_TITLE}}` | 浏览器标题，来自 `meta.title` |
| `{{REPORT_JSON}}` | 整份报告数据，由脚本注入 |

### 2.2 `report-data.json`

```json
{
  "meta": {
    "title": "",
    "run_id": "",
    "project_name": "",
    "design_url": "",
    "test_url": "",
    "platform": "iOS / Android / Web",
    "reviewer": "",
    "date": "",
    "chips": []
  },
  "pages": [{"id": "MAP-001", "name": "", "route": "", "platform": "H5", "designShot": "", "actualShot": ""}],
  "issues": [{"id": "UI-001-01", "page_id": "MAP-001", "priority": "P1", "type": "颜色", "loc": "", "title": "", "expected": "", "actual": "", "fix": "", "status": "待修复"}]
}
```

`meta` 必填基础项目信息（报告摘要下「一、基础项目信息」表）：`project_name`（项目名称）、`design_url`（设计稿链接）、`test_url`（研发测试链接）、`platform`（验收平台，写 `iOS` / `Android` / `Web` 或其组合）、`reviewer`（验收人员）、`date`（验收日期）。缺项显示「—」。兼容旧字段：`project`→项目名称，`figma_url`→设计稿链接。链接只渲染 `http://` / `https://`。

页面必填：`id`、`name`、`route`、`platform`。有截图时写相对路径 `designShot` / `actualShot`。实现稿标注用 `marks.actual: [left%, top%, width%, height%]`。

问题必填：`id`、`page_id` 或 `pi`、`priority`、`type`、`loc`、`title`、`expected`、`actual`、`fix`、`status`。`priority` 写 `高`/`中`/`低` 或 `P0`–`P3`（高→P1、中→P2、低→P3）。`type` 用 `颜色`/`字体`/`间距`/`圆角`/`布局`/`层级`/`图标`。只写确认偏差，不要写检查通过的维度。`status` 用 `待确认 / 待修复 / 修复中 / 待回归 / 已关闭`。

夹具见 `examples/report-data.demo.json`。

### 2.3 必须出现的模板结构

渲染后的 HTML 必须包含：`AI UI 验收工作台`、`#summary`、`#projectInfo`、`#gates`、`#dist`、`#pages`、`#fix`、`#method`、`#signoff`、`#drawer`。缺少任一项视为未按模板生成。
