# Qieman Figma × Frontend 自动映射 Skill · v1.0

**定位：** Figma 和前端代码均已存在。本 Skill 自动采集“需求范围内”已开发测试页面及其交互状态、Figma Frame ID，并基于文本／标题／截图及可选 AI 视觉判别生成一对多映射表。**不生成、不修改前端页面。**

## 1. 安装

macOS / Linux / Cursor Terminal / Codex Terminal：

```bash
cd qieman-figma-frontend-mapper
sh setup.sh
cp .env.example .env
cp config.example.json config.json
```

手动编辑 `.env`：

```ini
FIGMA_TOKEN=xxxx          # Figma 授权，file_content:read
OPENAI_API_KEY=           # 可选，仅在获准发送页面截图时填写
OPENAI_MODEL=gpt-4.1-mini # 可改为企业批准使用的支持图像输入的模型
TEST_USERNAME=            # 可选，测试账号
TEST_PASSWORD=            # 可选，测试账号
```

编辑 `config.json` 中的真实值：

- `figma_urls`: 一个或多个 Figma **文件**链接。不带 `node-id` 时扫描文件里的顶层 Frame。带 `node-id` 时只取该节点：画布、Section、Group 会导出里面直接摆放的每一张画面，包含实例；单张 Frame / 实例只导出自己的完整边界，不导出内部组件。缺图留空，不能用别的 Frame 补位。同时提供不带 `node-id` 的整文件链接时，再扫描该文件的顶层 Frame。
- `frontend.entry_urls`: 需求在测试环境的一个或多个**真实入口地址**。**不需要列出 20 个子页面 URL。**
- `frontend.allowed_origins`: 授权探索的域名与端口，例如 `https://qa.company.internal`。非指定域名一律禁止访问。
- `frontend.include_path_prefixes`: 限制到具体需求的路由前缀，例如 `['/planning']`。留空会探索同域其他页面，不推荐。
- `frontend.repo_path`: 可选，指向已开发前端项目本地源码目录，自动提取静态路由候选；以浏览器实际访问作为最终 URL 证据。
- `frontend.storage_state`: 可选，Playwright 生成的已登录 JSON（含敏感 Cookie，勿提交仓库）。
- `frontend.login`: 可选，自动登录专用测试账号；具体示例见下方。
- `frontend.block_mutations`: 默认 `true`，阻断浏览器发出的 POST/PUT/PATCH/DELETE 请求以防误操作。若系统只有 POST GraphQL 查询，可能导致页面无法渲染；只有在隔离只读 QA 环境才可酌情改为 `false`。
- `matching.use_ai`: 默认示例为 `true`，但 `OPENAI_API_KEY` 未设置时自动回退规则候选并记录原因。如组织不允许上传测试页面截图，**务必设为 `false`**。

```bash
./run.sh config.json
```

打开 `output/investment-planning/report.html`（取决于 output_dir）。

## 2. 自动测试登录（可选）

登录页不是需求范围中的一部分，可以指定单独登录地址；仅用于获得浏览器会话，不采集登录页截图：

```json
"login": {
  "url": "https://test.example.com/login",
  "username_env": "TEST_USERNAME",
  "password_env": "TEST_PASSWORD",
  "username_selector": "input[name='username']",
  "password_selector": "input[type='password']",
  "submit_selector": "button[type='submit']"
}
```

必须使用**独立、最小权限的测试账户**，不能使用真实交易账户。若有 MFA / CAPTCHA / SSO，应由企业授权测试账号及登录态管理，不得规避认证。

## 3. 三阶段独立调试

```bash
./run.sh config.json --step figma
./run.sh config.json --step frontend
./run.sh config.json --step match
```

`--step figma` 会重采 Figma，读取已有 frontend inventory 继续生成映射；`--step frontend` 会重采前端，读取已有 Figma inventory。首次使用建议 `--step all`。

## 4. 零远程依赖的演示（验证包是否安装正确）

```bash
.venv/bin/python scripts/run.py --config examples/config.demo.json --demo
.venv/bin/python -m unittest discover -s tests -v
```

该演示输出是**构造的离线假数据**，仅用于回归测试。**不代表你的真实 Figma 或真实测试页面已经被扫描**。

## 5. 输出文件与状态

| 文件 | 内容 |
| --- | --- |
| `figma-frames.json` | 真实 `file_key`、`frame_id`、Frame 名称、所属 PAGE、画布尺寸、文本、源链接、截图 |
| `frontend-inventory.json` | 实测 URL、标题、可见文本、交互状态、点击重放步骤、截图、抓取错误 |
| `figma-url-mapping.json` | 每个 Frame 的推荐前端页面（允许多个 Frame 指向同一 URL）、候选 Top K、证据 |
| `figma-url-mapping.csv` | 可用 Excel / 飞书打开的映射表 |
| `summary.json` | 统计、采集失败、探索队列剩余长度 |
| `report.html` | 原稿和前端截图并排查看、过滤状态、跳转 URL |

状态解释：

- `auto_matched`：规则达到阈值，或开启 AI 且 AI 及基础证据同时过阈值。**不等于人工验收通过。**
- `needs_review`：有候选，但证据不足或候选接近，报告保留 Top K 以供进一步自动化或人工排查。
- `unmatched`：没有有效候选或 AI 明确无法判断，**不强制匹配**。

## 6. 为什么仍不能数学上保证“发现所有页面”？

- 前端 SPA 里的 Tab / 弹窗可能保持相同 URL。结果用 `URL + actions + state_id` 唯一标识。
- 动态路由可能需要后端已存在的测试参数；无法从空白路径猜测 ID。
- 未暴露的页面、需不同权限的按钮、仅特定测试数据下出现的页面，都可能不可发现。
- `max_states` / `max_depth` / `max_actions_per_state` 是明确的自动探索上限。
- 为了安全，默认不自动点击金融交易、删除、提交、保存等有副作用的动作；必须通过授权的预制测试状态/数据来覆盖它们。
- 非 GET 网络请求默认被拦截，可能阻止部分前端使用 POST 查询接口获取页面数据。

推荐让 CI 每次构建发布后触发该脚本，保存报告供设计 / 测试检查，并监测发现数量异常和未匹配数。首次部署需完成一次性网络和权限配置；后续可无人值守运行。

## 7. 安全与限制

**任何运行前，都应将测试域名锁定到允许列表，并限定需求范围。** `.env`、`output/`、Playwright 登录状态、截图均可能包含内部隐私信息，不应随代码公开；包内 `.gitignore` 已默认排除这些文件。可选 AI 功能会向配置的云端模型服务发送截图、文案与候选链接：仅在公司安全与合规审批允许后开启。

运行失败优先检查：Token `file_content:read`，VPN / 内网可达性，浏览器驱动是否安装，测试账号是否过期，URL 前缀是否覆盖真实跳转，`block_mutations` 是否阻断 GraphQL 请求，以及 Figma 文件是否含嵌套 Frame。
