# 脚本说明

本文档描述 `qieman-ui-acceptance-automation` 的脚本契约。报告必须由模板渲染，禁止手写 HTML。

## 脚本列表

| 脚本 | 功能 |
|------|------|
| `run.py` | 统一执行映射、审查、模板渲染 |
| `render_report.py` | 只按 V1.1 模板渲染报告 |
| `reporting.py` | 模板渲染库 |
| `report_model.py` | 报告数据归一化 |
| `audit.py` | 视觉/交互审查。不把设计稿文案、占位图与实现内容的差异记为问题 |
| `wecom_flow.py` | 企微签单与修复单 |
| `_build_report_template.py` | 从 V1.1 壳重新生成官方模板 |

---

### render_report.py

把 `report-data.json` 或 `pages.json` + `issues.json` 填进官方模板，输出 `ui-acceptance-report.html`。Agent 走查后必须调用本脚本，不得手写报告。

**入参：**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `--data-dir` | string | ❌ | 含 `report-data.json` 或 `pages.json` + `issues.json` 的目录 |
| `--data` | string | ❌ | 完整 `report-data.json` 路径。与 `--data-dir` 二选一 |
| `--out` | string | ❌ | 输出目录，默认与数据目录相同 |
| `--template` | string | ❌ | 覆盖模板路径，默认 `templates/ui-acceptance-report.html` |
| `--task-id` | string | ❌ | 任务名，写入标题 |

**出参：**
| 字段 | 类型 | 说明 |
|------|------|------|
| `ui-acceptance-report.html` | file | V1.1 走查报告 |
| `report-data.json` | file | 归一化后的报告数据 |
| `issues.json` / `issues.csv` | file | 问题清单 |
| `summary-acceptance.json` | file | 还原度与验收结论 |

**使用示例：**
```bash
python3 {base_dir}/scripts/render_report.py --data-dir output/<task>
python3 {base_dir}/scripts/render_report.py --data examples/report-data.demo.json --out /tmp/ui-report-demo
```

---

### reporting.py

模板渲染库。`write_acceptance()` 给流水线用；`render_from_dir()` / `render_payload()` 给 Agent 补数据后渲染。

**入参：**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `out_dir` | string | ✅ | 输出目录 |
| `template_file` | string | ❌ | 官方模板路径 |

**出参：**
| 字段 | 类型 | 说明 |
|------|------|------|
| `summary` | object | 与 `summary-acceptance.json` 相同 |

**使用示例：**
```bash
python3 -c "import sys; sys.path.insert(0,'{base_dir}/scripts'); from reporting import render_from_dir; render_from_dir('output/<task>')"
```

---

### report_model.py

把流水线 issues、Agent 手写 pages/issues 归一成 V1.1 的 `REPORT` JSON，并校验模板占位符。

**入参：**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `raw` | object | ✅ | `pages` / `issues` / `meta` |
| `out_dir` | string | ✅ | 用于把截图改成相对路径 |

**出参：**
| 字段 | 类型 | 说明 |
|------|------|------|
| `payload.pages` | array | 归一化页面 |
| `payload.issues` | array | 归一化问题。`priority` 接受 `高`/`中`/`低`（→ P1/P2/P3）；`type` 归一为 颜色/字体/间距/圆角/布局/层级/图标 |
| `payload.meta` | object | 标题、轮次，以及基础项目信息：`project_name` / `design_url` / `test_url` / `platform`（iOS / Android / Web）/ `reviewer` / `date` |

---

### audit.py

审查已部署页面。视觉只核样式参数，不把设计稿假数据、占位图与实现真实文案、真实图片的差异记为问题。

---

### run.py

完整流水线：映射 → 审查 → 调 `reporting.write_acceptance`。

**入参：**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `--config` | string | ❌ | 配置文件，默认 `config.json` |
| `--demo` | boolean | ❌ | 离线演示 |
| `--step` | string | ❌ | `all` / `figma` / `frontend` / `match` / `audit` |

**使用示例：**
```bash
python3 {base_dir}/scripts/run.py --config config.json
```

---

### wecom_flow.py

报告生成后的企微签单。详见 [08-wecom-signoff-flow.md](./08-wecom-signoff-flow.md)。

**使用示例：**
```bash
python3 {base_dir}/scripts/wecom_flow.py notify-designer --report-dir output/<task> --roles rules/wecom-roles.json --dry-run
```
