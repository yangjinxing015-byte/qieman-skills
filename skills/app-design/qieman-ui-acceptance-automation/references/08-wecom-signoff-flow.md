# 企业微信签单与修复单

走查报告生成后，按这条路径流转。技能不能代替设计师签单，也不能在设计师确认前把修复单发给前端。

```text
UI走查Skill
  → 4A 角色检查（UI设计师 / 前端 / 测试 / 产品）
  → 企微发给签单确认人（报告链接 + 摘要）
  → 设计师在企微确认
  → 回写本技能
       ├─ 通过：通知验收群，归档
       └─ 不通过：生成 P0–P3 修复单，发给项目前端负责人
            → 前端修复并回写完成
            → 重新走查
            → 再次发给设计师
            → 直到通过，或达到最大轮次
```

## 4A

发送签单消息只要求签单确认人有姓名和 userid。前端负责人在设计师退回、需要生成修复单时才必填。测试和产品可以后补，用于归档抄送。

| 角色 | 职责 |
|---|---|
| ui_designer | 签单确认人。只有这个人的确认能把结论写成通过或不通过 |
| frontend_owner | 项目前端负责人。只在退回后接收修复单 |
| qa | 测试，抄送，可后补 |
| pm | 产品，抄送，可后补 |

签单确认人没填时不发消息。签单消息只发到设计师个人通知机器人，环境变量是 `WECOM_WEBHOOK_DESIGNER`，不发到验收群。群机器人地址 `WECOM_WEBHOOK_GROUP` 只留给后续归档，两个地址都不写入仓库。

## 发给设计师

消息包含：需求、轮次、验收结论、还原度、P0–P3 数量、待确认数量、原因、报告链接。配置了 `confirm_base_url` 时附带「确认通过」「退回修复」链接。没配公网地址时，设计师直接回复「通过」或「不通过」，由本技能回写。这条消息不发到群。

待确认问题出现在摘要里，不进入修复单，也不扣分。

## 设计师确认之后

- **通过：** 给验收群发归档通知。状态改为已归档。不再生成修复单。
- **不通过：** 用本批次去重后的有效未修复问题生成修复单，发给前端负责人。同一根因仍是一条，并保留发生位置。

修复单字段：修复单号、页面/组件、级别、设计预期、实际表现、设计值 → 实际值、修复方向、Figma 节点。

## 修复与复验

前端只能把修复单里的问题标成已修复。全部标完后进入待复验，重新走查，再发给设计师。轮次超过 `max_rounds`（默认 3）时停止并通知验收群，不再自动循环。

## 命令

```bash
python3 scripts/wecom_flow.py check-roles --roles rules/wecom-roles.json
python3 scripts/wecom_flow.py notify-designer --report-dir output/<task> --roles rules/wecom-roles.json --dry-run
python3 scripts/wecom_flow.py decide --report-dir output/<task> --roles rules/wecom-roles.json --result reject --token <token>
python3 scripts/wecom_flow.py mark-fixed --report-dir output/<task> --roles rules/wecom-roles.json --by <前端userid> --issue UI-001-01
python3 scripts/wecom_flow.py serve --report-dir output/<task> --roles rules/wecom-roles.json --host 127.0.0.1 --port 8788
```

确认服务默认只监听本机。给企微点击链接用时，把 `confirm_base_url` 设成可达地址，再把服务暴露出去。不要把 webhook 打进日志或报告。
