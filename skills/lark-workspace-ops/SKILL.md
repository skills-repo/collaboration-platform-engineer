---
name: lark-workspace-ops
description: >-
  飞书/Lark 工作区操作：Base 多维表格实体解析与 Block 树、云文档 fetch/create/update、
  IM 消息读写与身份选择；先解析再动手，先读后写，权限失败按 scope/ACL 修复。
  触发词："飞书"、"Lark"、"多维表格"、"bitable"、"lark-cli"、"lark-base"。
source:
  type: derived
  repo: larksuite/cli
  path: skills/lark-base/SKILL.md
  version: 1.0.0
  updated: 2026-12-17
  upstream: https://github.com/larksuite/cli/blob/main/skills/lark-base/SKILL.md
  derives_from: "改编自 larksuite/cli 官方 skills/lark-base + lark-doc + lark-im（skills.sh 单技能约 51.5万–52.3万 installs，⭐18437，2026-12-17 活跃）：保留实体解析、Block 资源模型、Shortcut 路由与身份选择主线，本地化重写并补交付证据门禁。"
metadata:
  author: skills-repo
  category: 企业协作平台
  difficulty: 进阶
  version: 1.0.0
---

# 飞书 / Lark 工作区操作

> 飞书 CLI 的核心不是记命令，而是**先解析实体、再选身份、后执行**：`base_token`、`doc_token`、`chat_id` 搞错，后面全盘皆错。

## 何时使用

- 用户给出 `/base/`、`/app/`、`/docx/`、`/wiki/` 链接，要求读表、写记录、改文档或发消息
- 用户用标题/关键词要求定位某个多维表格、文档或会话
- 在 Base 中创建表/字段/记录/视图，或处理公式、lookup、表单、仪表盘、workflow
- 读取、创建、语义改写云文档，插入或下载素材，检查历史版本
- 读取或发送 IM 消息，且需要明确 user / bot 身份边界

## 核心决策

1. **身份优先**：文档与 Base 默认 `--as user`；只有用户明确要求应用身份才用 `--as bot`。权限失败先按 scope / 资源 ACL 修复，不擅自换操作者。
2. **先解析实体**：有 URL → `lark-cli base +url-resolve --url '<url>' --as user`；只有标题 → `+title-resolve`；多候选必须消歧或请用户选择，不按名称猜 token。
3. **Base 是资源树**：`folder/table/docx/dashboard/workflow` 都是 Block；Advanced Permission / Role 是 Base 级配置，不属于 Block。BaseApp（AppMode）不是 Base 别名，`/app/` 链接返回 `app_token`、`workspace_token`、`page_id`。
4. **文档按 Shortcut 路由**：读取 `+fetch`、创建 `+create`、语义改写 `+update`；素材插入/下载走 `+media-*`，历史版本走 `+history-*`。不要一次性加载所有 reference。
5. **IM 读写分离**：读取会话与发送消息的坐标必须是解析得到的 `chat_id`；发送给非授权人前先确认会话在可发送范围内。
6. **认证错误处理**：仅在遇到未认证、token、身份或 scope 错误时读取认证技能并修复；不在每次任务开头预跑 `auth status --verify`。

## 工作流

```
解析链接/标题 → 确定实体类型与 token → 选择 user/bot 身份
  → 读对应 Shortcut 的 reference → 执行（先读后写）
  → 回读验证（记录/文档/消息状态）→ 输出坐标与证据
```

```bash
lark-cli base +url-resolve --url '<url>' --as user
lark-cli base +title-resolve --title '<keyword>' --as user
lark-cli base +base-get --base-token '<token>' --as user
lark-cli docs +fetch --doc-token '<token>' --as user
```

## 坑与边界

- `/page/<token>` 是妙搭应用，不是飞书云文档；`doubao.com` 的 `/docx/`、`/wiki/` 才按文档路由。
- 文件导入/导出、权限管理、找文档归 `lark-drive`；独立评论操作归 Drive，随正文读取的评论用 `docs +fetch`。
- 批量写 Base 前先回读字段 schema；把公式字段当普通文本写会失败或污染数据。
- 工具只输出候选与证据，不替用户决定业务归属，也不绕过平台权限。
- 身份、scope、跨用户数据访问与最小权限原则见 [../../references/identity-permission-and-scope.md](../../references/identity-permission-and-scope.md)。
- 交付证据与回读验证见 [../../references/delivery-and-verification.md](../../references/delivery-and-verification.md)。
