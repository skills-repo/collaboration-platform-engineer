# 企业协作平台工程师（collaboration-platform-engineer）

> 飞书/Lark、企业微信、腾讯会议的文档/表格/消息/会务操作与跨平台护栏技能库（superpower Level A）。

把 AI 助手变成协作平台工程搭档：先解析实体与身份，再按读写分级动手，最后用回读证据交付。
三个平台子技能改编自官方社区技能（`derived`），跨平台护栏为原创（`original`，占 1/4）。

## 安装

```bash
# 整库安装（推荐）：拿到路由层 + 全部 references/scripts/assets
npx skills add skills-repo/collaboration-platform-engineer

# 单技能安装：只要某一个细粒度能力
npx skills add skills-repo/collaboration-platform-engineer@lark-workspace-ops
npx skills add skills-repo/collaboration-platform-engineer@wecom-workspace-ops
npx skills add skills-repo/collaboration-platform-engineer@tmeet-meeting-ops
npx skills add skills-repo/collaboration-platform-engineer@platform-guardrails
```

## 技能清单

| 子技能 | 覆盖 | 来源 |
|--------|------|------|
| `lark-workspace-ops` | 飞书/Lark Base Block 树、云文档 fetch/create/update、IM 身份与消息 | derived ← larksuite/cli（官方，约 52 万 installs） |
| `wecom-workspace-ops` | 企微文档四类型、智能表格记录/样式、会话范围与消息发送 | derived ← wecomteam/wecom-cli（官方，1.6万–3.0万 installs） |
| `tmeet-meeting-ops` | 腾讯会议会务、录制检索与权限、纪要/逐字稿、参会报告 | derived ← tencentcloud/tencentmeeting-cli（官方，8.9K installs） |
| `platform-guardrails` | 跨平台的身份最小权限、凭据处理、写入确认与审计证据 | original（本库原创） |

## 架构（superpower Level A）

```text
SKILL.md          L1 路由层（唯一入口）
references/       L2 深层 playbook（4 篇，按需加载）
skills/           L3 细粒度子技能（4 个，可单独安装）
scripts/          L4 确定性门禁脚本（2 个，带 --selfcheck）
assets/           L5 可复用模板（2 个 JSON 清单）
```

四篇 references 主题：平台选型与边界、身份与权限、工作区操作通用流程、交付与验证框架。

## 确定性脚本

```bash
python3 scripts/collab_manifest_gate.py --input assets/operation-manifest.example.json --strict --json
python3 scripts/collab_manifest_gate.py --selfcheck --json
python3 scripts/credential_scan.py --input assets/operation-manifest.example.json --strict --json
python3 scripts/credential_scan.py --selfcheck --json
```

脚本只做字段级门禁与凭据候选发现，不连接平台、不替用户执行写操作、不提供合规结论。

## 边界

- iPaaS / n8n / Zapier 流程 → `skills-repo/no-code-automation-engineer`
- CMS / Webflow / 内容平台 → `skills-repo/cms-platform-engineer`
- 店铺 / 订单 / 支付 → `skills-repo/ecommerce-master`
- 公众号 / 小红书 / X 发布 → `skills-repo/content-creator`、`skills-repo/x-persona-operator`
- 浏览器登录态与页面操作 → `skills-repo/ai-fullstack-engineer`

## 来源与授权

子技能来源 URL 与上游真实路径见各子技能 `source` 字段，均已用
`gh api repos/<o>/<r>/git/trees/HEAD?recursive=1` 实测。上游许可证：Lark CLI / WeCom CLI / tmeet CLI 均为 MIT。
本库采用 MIT 许可证。
