---
name: platform-guardrails
description: >-
  跨协作平台的身份最小权限、凭据处理、写入授权、速率与错误处理、隐私边界和审计证据护栏；
  在同时或连续操作飞书/企微/腾讯会议、或任务涉及群发/权限变更/敏感字段时使用。
  触发词："最小权限"、"scope"、"webhook 密钥"、"群发确认"、"审计证据"、"凭据泄露"。
source:
  type: original
  repo: skills-repo/collaboration-platform-engineer
  path: skills/platform-guardrails/SKILL.md
  version: 1.0.0
  updated: 2026-12-18
metadata:
  author: skills-repo
  category: 企业协作平台
  difficulty: 进阶
  version: 1.0.0
---

# 协作平台安全护栏

> 跨平台的危险不在单条命令，而在**身份串用、凭据落盘、越权群发和写后无证据**：这四件事必须先拦住，再谈自动化。

## 何时使用

- 同一任务跨两个及以上协作平台读写数据
- 涉及应用身份 / bot、Webhook、OAuth Token、scope 或资源 ACL 变更
- 需要向多人、群聊或会议全体成员发送消息/邀请
- 导出表格、文档、纪要、逐字稿等可能含个人信息的内容
- 要把自动化操作交付给他人复核或作为审计材料

## 核心决策

1. **身份不混用**：每个平台显式记录操作者身份（user / bot / app）与来源；不在同一流程里静默切换身份来绕过权限。权限失败 → 报缺 scope / ACL，等用户确认修复路径。
2. **凭据不落盘**：密钥、Token、Webhook URL 只从环境变量或用户临时输入读取；不写入 manifest、日志、commit 或错误回显。扫描候选可用 [../../scripts/credential_scan.py](../../scripts/credential_scan.py)。
3. **写入三确认**：写操作前确认「目标坐标」「作用范围」「是否可回滚」。群发、全量覆盖、踢人、取消会议、权限扩大必须得到用户明确确认，或用 dry-run 先展示清单。
4. **速率与幂等**：批量读写先估数量与频率；遇限流按指数退避，不并发猛冲。写记录/发消息带幂等键或先查重，避免重试造成重复通知。
5. **隐私最小化**：读取只取回答所需字段；不批量导出身份证、银行卡、住址、健康等可识别自然人字段。发现敏感字段 → 停止并说明原因。
6. **证据闭环**：每次写操作留下平台、坐标、身份、时间、回读结果和失败处理；交付清单用 [../../assets/operation-manifest.example.json](../../assets/operation-manifest.example.json)，并用 [../../scripts/collab_manifest_gate.py](../../scripts/collab_manifest_gate.py) 做字段门禁。

## 快速检查清单

- [ ] 已明确本平台身份与授权来源
- [ ] 命令/参数中没有明文密钥或 Webhook 完整 URL
- [ ] 写操作已确认目标、范围与回滚方式
- [ ] 限流/失败有退避或兜底，且兜底经过授权
- [ ] 写后已回读验证，证据写入 manifest
- [ ] 敏感字段未进入输出、日志或附件

## 边界

本技能只提供护栏与检查清单，不代替平台官方权限文档、不替用户做合规判断、不绕过平台风控。具体平台操作见
[lark-workspace-ops](../lark-workspace-ops/SKILL.md)、[wecom-workspace-ops](../wecom-workspace-ops/SKILL.md)、
[tmeet-meeting-ops](../tmeet-meeting-ops/SKILL.md)。
