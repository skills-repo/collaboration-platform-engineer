---
name: collaboration-platform-engineer
description: >-
  企业协作平台工程技能库：飞书/Lark 多维表格与云文档、企微智能表格与会话消息、
  腾讯会议会务与录制权限，以及跨平台身份最小权限、凭据处理与交付证据门禁；
  用实体解析、读写分级和三层验证，把"猜坐标、盲写入"升级为可回读、可交接的协作自动化。
  触发词："飞书"、"Lark"、"企业微信"、"WeCom"、"腾讯会议"、"tmeet"、"协作平台权限"。
agent_created: true
metadata:
  version: 1.0.0
  category: 企业协作平台
  difficulty: 进阶
  architecture: superpower
---

# 企业协作平台工程师

> 把 AI 助手变成一名协作平台工程搭档：先解析实体与身份，再按读写分级动手，最后用回读证据交付。

本技能采用 **superpower 架构**：`SKILL.md` 只做路由，深层 playbook 放在 `references/` 中
**按需加载**，细粒度能力放在 `skills/` 子技能，确定性任务交给 `scripts/`，可复用模板放在 `assets/`。

覆盖飞书/Lark、企业微信、腾讯会议的文档/表格/消息/会务操作与跨平台护栏；不提供反检测、群控、
刷量或绕过审批的实现。与 `no-code-automation-engineer`（iPaaS 流程）、`ecommerce-master`（店铺运营）、
`office-master`（Office 文件）、`ai-fullstack-engineer`（浏览器执行）是协作关系。

## 何时使用

- 用户给出飞书 `/base/`、`/app/`、`/docx/` 链接，要求读写多维表格或云文档
- 用户要求搜索企微文档、改智能表格记录/样式，或向授权会话发消息
- 用户要求创建/查询腾讯会议、检索录制、读取纪要/逐字稿或申请观看权限
- 任务跨两个及以上协作平台，或涉及群发、权限扩大、不可逆操作
- 需要把协作平台操作写成带坐标、身份、回读证据的可交接交付物

## 能力索引（超级技能路由）

| 任务 | 读取 / 调用 | 关键词（grep 线索） |
|------|------------|---------------------|
| 平台选型、坐标对照、与相邻仓库边界 | [references/platform-selection-and-boundaries.md](references/platform-selection-and-boundaries.md) | 选型 Lark WeCom Tmeet BaseApp chat_id meeting_id 边界 |
| 身份、scope、凭据、写入授权与隐私红线 | [references/identity-permission-and-scope.md](references/identity-permission-and-scope.md) | user bot scope ACL 851003 最小权限 凭据 隐私 |
| 定位→读→写→回读→交付通用流程与错误分类 | [references/workspace-operations-playbook.md](references/workspace-operations-playbook.md) | url-resolve title-resolve 幂等 限流 回读 错误分类 |
| 三层验证、manifest 字段、回滚与交接 | [references/delivery-and-verification.md](references/delivery-and-verification.md) | L1 L2 L3 evidence rollback known_unknowns 门禁 |
| 飞书/Lark 工作区操作 | [skills/lark-workspace-ops/SKILL.md](skills/lark-workspace-ops/SKILL.md) | 飞书 Lark lark-cli base_token Block docs +fetch --as user |
| 企业微信工作区操作 | [skills/wecom-workspace-ops/SKILL.md](skills/wecom-workspace-ops/SKILL.md) | 企微 WeCom wecom-cli whoami sessions smartsheet 851003 |
| 腾讯会议会务操作 | [skills/tmeet-meeting-ops/SKILL.md](skills/tmeet-meeting-ops/SKILL.md) | 腾讯会议 tmeet meeting record 逐字稿 permission-apply |
| 跨平台护栏与检查清单 | [skills/platform-guardrails/SKILL.md](skills/platform-guardrails/SKILL.md) | 最小权限 webhook 群发确认 审计证据 凭据泄露 |
| manifest 字段完备性门禁 | [scripts/collab_manifest_gate.py](scripts/collab_manifest_gate.py) | collab_manifest_gate strict selfcheck readback evidence |
| 疑似凭据候选发现 | [scripts/credential_scan.py](scripts/credential_scan.py) | credential_scan strict selfcheck webhook token candidate |
| 操作清单模板 | [assets/operation-manifest.example.json](assets/operation-manifest.example.json) | platform operation target identity verifications rollback |
| 权限审阅模板 | [assets/permission-review.example.json](assets/permission-review.example.json) | requested_scope resource_acl credential_handling evidence |

> 路由规则：判断、选型、边界问题读 `references/`；要动手做某平台任务调 `skills/`；
> 可重复检查交给 `scripts/`；产物模板从 `assets/` 复制。子技能回链用 `../../references/x.md`。

## 内置脚本（确定性、可重复执行）

- [scripts/collab_manifest_gate.py](scripts/collab_manifest_gate.py) — 校验 manifest 必填字段、枚举、状态、读回证据与回滚；`--selfcheck` 自证。
- [scripts/credential_scan.py](scripts/credential_scan.py) — 发现疑似密钥/Webhook/Plain token 候选；只报候选，不判定意图。

```bash
python3 scripts/collab_manifest_gate.py --input assets/operation-manifest.example.json --strict --json
python3 scripts/collab_manifest_gate.py --selfcheck --json
python3 scripts/credential_scan.py --input assets/operation-manifest.example.json --strict --json
python3 scripts/credential_scan.py --selfcheck --json
```

## 模板资源

- [assets/operation-manifest.example.json](assets/operation-manifest.example.json) — 操作清单：目标坐标、身份、变更说明、三层验证证据。
- [assets/permission-review.example.json](assets/permission-review.example.json) — 权限审阅：scope、资源 ACL、凭据处理与证据。

## 核心原则（始终遵循）

1. **先解析后操作**：URL/token/标题必须解析成唯一坐标，多候选请用户消歧。
2. **身份不混用**：user/bot/app 显式记录；权限失败报缺什么，不静默换身份绕过。
3. **读写分级**：读最小化字段；广域与不可逆写必须确认范围与回滚。
4. **回读为准**：命令 RC=0 不算成功，写入后用另一条读命令验证。
5. **渐进式加载**：先读路由表与对应 `references/`，再进入子技能；不凭记忆猜 CLI 参数。
6. **明确边界**：脚本只做字段与候选门禁，不连平台、不替用户审批、不给合规结论。

## 与其他技能协作

- iPaaS / n8n / Zapier 流程 → `skills-repo/no-code-automation-engineer`
- 店铺/商品/订单/支付 → `skills-repo/ecommerce-master`
- 公众号/小红书/X 内容发布 → `skills-repo/content-creator`、`skills-repo/x-persona-operator`
- 浏览器登录态与页面操作 → `skills-repo/ai-fullstack-engineer`
- Office 文档转换与 PPT → `skills-repo/office-master`
