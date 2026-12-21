# 执行边界、输入与输出

## 输入

- 必选：测试环境可达入口 URL（通常一个需求入口即可）、允许域名/需求 path 前缀、Figma 文件链接。
- 凭证：`FIGMA_TOKEN`（读取文件权限），隔离 QA 账号登录态（如需要）；严禁写入仓库、截图和报告。
- 可选：本地前端仓库路由扫描 `frontend.repo_path`、交互设计规格 `rules/interaction-spec.example.json`、已知问题库。
- 一个 URL 可以对应多个 Figma Frame（Tab、弹窗、展开态）；记录 UI 状态回放动作而不是编造不同 URL。
- Figma 链接里的 `node-id` 是采集范围。画布或分组下的每一张已摆放画面都要单独导出；单张画面只导出该节点。导出失败的画面在报告里留空。

## 运行

1. 范围检查：强制明确 allowed_origins 和路径前缀，不可扫描无关系统。
2. 前端探索 + Figma 节点遍历；失败/不可达继续处理并记录。
3. 候选映射保留证据与低置信度状态；无匹配不强制成对。
4. 审查浏览器状态（PC/H5）。视觉走查必须调用 Figma MCP，按 `references/01-ui-visual-rules.md` 的 V01–V10 与 §3.2 维度清单核对。只看样式，不看文案和图片内容。问题清单字段与 高/中/低 见 `references/05-issue-priority-and-dedup.md`。只写确认偏差，不写检查通过的维度。通过条件是 Figma 属性值与对应 Token 完全一致。设计稿截图只用于报告展示，不在设计稿上标注。截图像似不能放行。只比较相同尺寸、相同状态、相同滚动位置。
5. 对已确认的设计参数偏差按 `references/05-issue-priority-and-dedup.md` 标注、去重并划分 P0–P3，再计算还原度。待确认不扣分。只允许用 `scripts/render_report.py` 按 `templates/ui-acceptance-report.html` 生成报告，禁止手写 HTML。`report-data.json` 的 `meta` 必须填写基础项目信息（项目名称、设计稿链接、研发测试链接、验收平台、验收人员、验收日期），见 `references/07-report-contract.md`。代码效果不能反向覆盖设计基准。
6. 报告完成后按 `references/08-wecom-signoff-flow.md` 发给签单确认人。设计师退回后才生成修复单。没有 4A 角色或群机器人地址时，只保留报告，不发消息。

## 安全

- 按钮仅探索安全白名单；默认阻断 POST/PUT/PATCH/DELETE 请求。对使用 POST 读取数据的 GraphQL 需要明确授权调整，不应解除真实交易的安全隔离。
- 不自动提交表单、充值、买卖、删除、授权、投诉等操作。
- 单次执行有 max_states/max_depth/paths 最大范围限制，严禁无限爬取。
- 无法自动认证（MFA/验证码等）不绕过；返回访问问题。

## 不保证的结果

- 无前端源码且不可从导航到达的页面、缺乏测试数据的动态路由不会自动“出现”。
- 无 PRD/Prototype 的隐藏交互设计意图不能仅靠静态 Frame 推断。
- 原生 iOS/Android 的暗黑模式和触控手势需额外设备自动化，当前浏览器流程不能替代。暗黑是否必测以产品或设计规范为准；不明确时标「待确认」。响应式必测宽度以产品支持范围和设计断点为准。
