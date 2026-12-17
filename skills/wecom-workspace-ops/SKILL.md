---
name: wecom-workspace-ops
description: >-
  企业微信工作区操作：先完成 wecomcli-shared 公共前置检查，再按 whoami/sessions 确定可发范围，
  执行文档搜索与权限、智能表格结构/记录/样式、会话消息与媒体发送，并以回读验证收尾。
  触发词："企业微信"、"WeCom"、"企微表格"、"smartsheet"、"wecom-cli"、"会话消息"。
source:
  type: derived
  repo: wecomteam/wecom-cli
  path: skills/wecomcli-doc-manage/SKILL.md
  version: 1.0.0
  updated: 2026-12-15
  upstream: https://github.com/wecomteam/wecom-cli/blob/main/skills/wecomcli-doc-manage/SKILL.md
  derives_from: "改编自 wecomteam/wecom-cli 官方 wecomcli-doc-manage + wecomcli-message + wecomcli-smartsheet（skills.sh 单技能 1.6万–3.0万 installs，⭐3480，2026-12-15 活跃）：保留公共前置检查、会话范围、文档类型路由与 851003 Webhook 兜底主线，本地化重写并补证据门禁。"
metadata:
  author: skills-repo
  category: 企业协作平台
  difficulty: 进阶
  version: 1.0.0
---

# 企业微信工作区操作

> 企微 CLI 的第一条规则不是命令，而是**前置检查**：`wecomcli-shared` 未完成时，任何读写都不允许开始。

## 何时使用

- 搜索最近浏览/创建的企微文档，改名、加成员或设置链接加入规则
- 创建或编辑智能表格（smartsheet）的子表、字段、记录、视图、图表与样式
- 查询可发送消息的会话范围，并向授权人或最近活跃会话发送文本/富媒体消息
- 遇到 `851003 / no authority` 等写入拒绝，需要判断是否走 Webhook 兜底

## 核心决策

1. **公共前置**：执行任何 `wecom-cli` 命令前，必须读取并完成 `wecomcli-shared`。未完成不调用任何工具，读数据也算。
2. **四种文档类型**：`doc`（在线文档）、`sheet`（在线表格）、`smartsheet`（智能表格）、`smartpage`（智能文档）。搜索接口还接受 `collect/ppt/mind/flow/journal/pdf` 过滤；改名、权限、加入规则仅支持四种主类型。
3. **发送范围**：用 `wecom-cli identity whoami` 获取授权人 ID 作为 `chat_id`；其他对象必须在 `wecom-cli message aibot sessions list` 返回的会话里。不在列表中的人/群 → 告知范围限制，不尝试绕过。
4. **表格定位**：未明确说「在线表格」且链接含 `/smartsheet/` 时走智能表格；`/sheet/` 走在线表格。搜索/改名/权限归文档管理技能，内容 CRUD 归智能表格技能。
5. **写入兜底**：智能表格记录新增/更新遇 `851003 / no authority`，先确认是权限问题还是字段规则问题；只有明确允许时才用 Webhook 兜底，并把兜底写进证据。
6. **读回验证**：写记录、改权限、发消息后都要回读一次（记录/成员/会话最后消息），输出坐标与结果，不以「命令没报错」为成功。

## 工作流

```
wecomcli-shared 前置检查 → whoami / sessions 确定范围
  → 文档/表格/消息路由 → 读参考文件 → 执行
  → 回读验证 → 输出 docid / sheet_id / record_id / chat_id 与证据
```

```bash
wecom-cli identity whoami
wecom-cli message aibot sessions list
wecom-cli doc search --json '{"keywords":[],"doc_types":["smartsheet"]}'
wecom-cli message send --json '<消息参数>'
```

## 坑与边界

- 搜索接口传他人 userid 也不能窥探其独占文档；结果只含当前调用者有权访问的文档。
- 发送图片/文件/语音/视频前，若没有 `media_id`，先走媒体上传；`type` 必须与发送时 `msg_type` 对齐。
- 批量导出含身份证、银行卡、住址、健康等可识别自然人字段 → 直接拒绝，不做「只导脱敏列」的变通。
- 平台写入失败的兜底要有用户授权与证据记录，不静默重试。
- 身份、scope 与数据边界见 [../../references/identity-permission-and-scope.md](../../references/identity-permission-and-scope.md)；工作流串联见 [../../references/workspace-operations-playbook.md](../../references/workspace-operations-playbook.md)。
