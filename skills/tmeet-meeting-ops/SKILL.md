---
name: tmeet-meeting-ops
description: >-
  腾讯会议 CLI 会务操作：OAuth 登录态、会议创建/查询/受邀人管理、录制检索与纪要/待办/逐字稿读取、
  分享权限申请、参会报告、会中控制与元宝笔记；通讯录仅用于已有会议动作的身份解析。
  触发词："腾讯会议"、"tmeet"、"会议纪要"、"逐字稿"、"录制权限"、"参会报告"。
source:
  type: derived
  repo: tencentcloud/tencentmeeting-cli
  path: skills/tmeet-skill/SKILL.md
  version: 1.0.0
  updated: 2026-12-17
  upstream: https://github.com/tencentcloud/tencentmeeting-cli/blob/main/skills/tmeet-skill/SKILL.md
  derives_from: "改编自 tencentcloud/tencentmeeting-cli 官方 tmeet-skill（skills.sh 8857 installs，⭐265，2026-12-17 活跃，MIT）：保留场景索引/命令总览双路由、读写分级与权限申请主线，本地化重写并补交付证据门禁。"
metadata:
  author: skills-repo
  category: 企业协作平台
  difficulty: 进阶
  version: 1.0.0
---

# 腾讯会议会务操作

> tmeet 的关键在于**场景分流**：先按用户意图命中场景手册，再按命令总览读对应 reference；不要一开始就加载全部文档。

## 何时使用

- 创建、改期、取消会议，或查询待开始/进行中/已结束会议
- 查找某时段的会议内容、某人的发言、跨会议题演进或跨场待办
- 已有文件 ID / 分享链接时读取纪要、待办、逐字稿、时间轴
- 查询或申请录制播放权限，核对分享范围与授权成员
- 导出参会报告、等候室记录，或执行呼叫入会/踢出/等候室管理

## 核心决策

1. **双路由**：「按时段批查 / 全量清点 / 按发言人 / 按关键词 / 跨会追溯 / 跨场待办」等先读场景手册；单命令需求直接按命令总览读对应 reference。
2. **登录态不参与加载判断**：直接执行场景或命令；报 `user config is empty` 才按常见错误处理（读 `tmeet auth login` / `auth status`）。
3. **读写分级**：`meeting get/list/search`、`record search/content/access`、`report/*`、`minutes/search|get` 是读；`meeting create/update/cancel`、`invitees-*`、`record share-set/settings-set/permission-apply`、`control/*` 是写。写前必须确认目标会议与对象。
4. **权限申请先预览**：`record permission-apply` 先预览要提交的申请范围，再提交；不替用户接受超出需要的观看权限。
5. **通讯录边界**：`tmeet contact search` 只用于把已有会议/录制动作中的姓名解析为 `open_id`，不用于通用查人。
6. **不可恢复操作**：`meeting cancel` 不可恢复；`invitees-replace` 是整体覆盖，执行前必须回读原列表并让用户确认。

## 工作流

```
识别场景 → 读场景手册/命令 reference → auth 报错才处理登录
  → 读目标会议/录制 → 执行写操作 → 回读（会议详情/邀请人列表/权限状态）
  → 输出会议号 / 文件 ID / 证据
```

```bash
tmeet auth status
tmeet meeting search --keyword '<主题>'
tmeet record search --keyword '<关键词>'
tmeet record content --file-id '<id>'
tmeet report participants --meeting-id '<id>'
```

## 坑与边界

- `record content` 返回的内容可能含个人隐私；只摘取与用户问题相关的段落，不整篇外泄。
- `control kick` / `call` 会改变会中成员状态，必须有明确用户指令，不能自动执行。
- `minutes` 是元宝笔记搜索/详情，不等于通用会议纪要生成；不在本技能里编造未记录的结论。
- 证据分层与交付清单见 [../../references/delivery-and-verification.md](../../references/delivery-and-verification.md)；权限边界见 [../../references/identity-permission-and-scope.md](../../references/identity-permission-and-scope.md)。
