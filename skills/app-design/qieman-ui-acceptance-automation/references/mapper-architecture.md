# 架构与映射边界

## 数据流

```mermaid
flowchart TD
  I[配置: 需求入口URL + Figma文件链接 + 只读权限] --> A[Agent A: 路由扫描 + Playwright安全遍历]
  I --> B[Agent B: Figma REST API完整文件树]
  A --> AA[前端URL + 交互回放 + 页面截图]
  B --> BB[File Key + Frame ID + 元数据 + 截图]
  AA --> C[Agent C: 文案/标题/图片评分 + 可选视觉AI]
  BB --> C
  C --> O[映射表CSV/JSON + HTML对照报告]
  C --> E[证据不足 -> needs_review / unmatched]
```

## 前端状态身份

- `state_id`: URL + 本次 DOM 可见文本 + 回放操作的哈希。
- `entry_url`: 重播的起点。
- `actions`: 可复现的安全点击 selector / 文案列表；同一 URL 不同 Tab/弹窗状态是不同记录。
- `url`: Playwright 最终实际访问到的 URL。候选路由只有成功访问后才列为页面记录。
- Browser BFS 有预算边界；遇到失效会话、跨域、POST 查询被拦截等时留下明确采集错误。

## Figma ID

- 用 `/v1/files/{key}` 获取整个文件节点树，提取所有 PAGE 下筛选范围内的 Frame，而非从截图 OCR 猜 ID。
- 用 `/v1/images/{key}?ids=...` 分批获取真实设计渲染（图片 URL 会过期，因此保存本地快照）。
- 唯一键 `file_key::frame_id`，`node-id=123-456` 对应 `123:456`。
- `node-id` 指向画布、Section 或 Group 时，导出该节点下直接摆放的每一张画面，类型包括 `FRAME`、`INSTANCE`、`COMPONENT`。指向单张画面时只渲染该节点的完整边界。截图必须来自该画面自己的节点 ID。
- `top-level` 忽略 Frame 内部的 Frame，但支持 SECTION / GROUP 中的顶层页面；`all` 全部递归，会包含内部容器和弹窗 Frame。

## 评分与决策

- 基础分结合设计文本在前端文本中的覆盖率、标题/Frame 名称、整体低频视觉外观粗相似度。文本和语义主导，视觉低权重。
- `auto_accept_threshold`、`min_margin` 控制自动接受；低质量分数不伪装为最终准确映射。
- 可选视觉 AI 把 Figma 图片与最相近 1~3 个真实页面状态截图比对，给出候选 ID、解释与置信度。**不会创造新的 URL**。
- 允许 Frame → 前端状态 **多对一**（同一 URL 不同状态）；不强制唯一匹配。
- 页面截图并不验证代码功能、数据口径或所有交互，报告仅为设计↔现有页面的候选映射证据。

## 推荐扩展

1. 将 QA 需求编号映射到 Git 分支/路由前缀，由 CI 自动填 `task_id` 和 `entry_urls`。
2. 测试页面埋入稳定的 `data-testid` / `data-design-frame-id`（如组织允许），大幅提高准确率。
3. 对需写操作或特定业务数据才能到达的状态，在测试库准备只读快照 / mock，而不是允许 Agent 自主提交交易。
4. 进一步配置截图视觉回归和状态覆盖统计；对 uncertain 报告执行二次 Agent 探索。
