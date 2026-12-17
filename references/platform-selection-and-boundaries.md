# 平台选型与边界

> 本 playbook 解决「这件事该走哪个平台、哪个技能，以及什么不该归本库」。子技能负责具体命令，本文件负责决策。

## 一、先认平台，再认命令

| 平台 | 主要协作对象 | 典型资源坐标 | 强项 | 不要用它做 |
|------|-------------|-------------|------|-----------|
| 飞书 / Lark（国内/国际版同产品） | 文档、多维表格、IM、日历、审批 | `base_token`、`doc_token`、`chat_id` | Base Block 树、文档 XML、user/bot 双身份 | 商品订单/店铺运营；通用前端页面 |
| 企业微信 WeCom | 企微文档、智能表格、机器人会话 | `docid`、`smartsheet` 的 `sheet_id/record_id`、`chat_id` | 会话范围受控、表格样式/图表、Webhook 兜底 | 公众号内容发布；通用微信支付 |
| 腾讯会议 Tmeet | 会议、录制、纪要、参会报告 | `meeting_id`、`file_id`、`open_id` | 会务生命周期、录制权限申请、跨会内容检索 | 通用查人；编造未记录的会议结论 |
| 钉钉 DingTalk（监测） | 文档、群、AI 表格 | `dingtalk-*` CLI 坐标 | 社区有活跃 CLI，但 skills.sh 头部 <1K | 本轮不作为 derived 主源；信号达标后再纳入 |

**去重提醒**：`open.feishu.cn@lark-*` 与 `larksuite/cli@lark-*` 是同一产品的国内/国际索引，统计独立源时只算 1 个。ClawHub 上的 `skills-sh:` 条目与 `@oomol` 包装器不另算作者源。

## 二、选型决策树

```
用户说的是「多维表格 / Base / bitable / /base/ 链接」 → 飞书 lark-workspace-ops
用户说的是「企微表格 / smartsheet / /smartsheet/ 链接」 → 企微 wecom-workspace-ops
用户说的是「会议 / 录制 / 纪要 / 逐字稿 / 参会人」 → 腾讯会议 tmeet-meeting-ops
用户同时跨两个平台，或涉及群发/权限/凭据/敏感字段 → 先读 platform-guardrails
用户说的是「发公众号 / 小红书 / X 帖子」 → content-creator / x-persona-operator
用户说的是「n8n / Zapier / HubSpot 流程」 → no-code-automation-engineer
用户说的是「商品 / 订单 / 支付 / 店铺」 → ecommerce-master
用户说的是「Odoo / NetSuite / SAP 模块」 → erp-platform-engineer
```

## 三、跨平台概念对照（避免把 A 的坐标用到 B）

| 概念 | 飞书 | 企微 | 腾讯会议 |
|------|------|------|---------|
| 身份 | `--as user` / `--as bot` | `identity whoami` 授权人 | OAuth login / `auth status` |
| 资源定位 | `+url-resolve` / `+title-resolve` | `doc search` / `docid` | `meeting search` / `record search` |
| 内容容器 | Base Block 树、Docx | 文档四类型、smartsheet 子表 | 会议 + 录制文件 |
| 人 | user_id / open_id（按 CLI 返回） | userid（`sessions list` 约束可发范围） | `open_id`（仅会议动作解析） |
| 写后回读 | `+base-get` / `docs +fetch` | 记录/成员/会话回读 | `meeting get` / `record access` |

## 四、边界红线

- 本库不提供通用浏览器自动化；需要登录态页面操作时转 `ai-fullstack-engineer/browser-ops`。
- 本库不做 Office 文件转换/PPT 排版；转 `office-master`。
- 本库不处理平台反检测、群控、刷量或绕过风控；遇到此类请求直接拒绝。
- 平台 CLI 未安装时，只输出命令与参数方案，不假装执行成功。

详细身份与权限规则见 [identity-permission-and-scope.md](identity-permission-and-scope.md)。
