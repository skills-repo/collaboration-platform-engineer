# Agent 使用指引 — collaboration-platform-engineer

## 加载顺序（渐进式）

1. 先读根目录 `SKILL.md` 的路由表，判断任务属于选型/权限/流程/交付中的哪一类。
2. 按路由只加载对应的 `references/<topic>.md`；不要一次性读完所有 playbook。
3. 具体动手时再读 `skills/<name>/SKILL.md`；子技能不依赖根技能已被读过。
4. 可重复检查调用 `scripts/`；产物模板从 `assets/` 复制后填写。

## 目录约定

- `references/` 放决策树、错误分类、验证框架；`skills/` 放可单独安装的平台能力。
- 子技能引用深度 playbook 必须写 `../../references/x.md`，不能写 `references/x.md`。
- `scripts/` 每个脚本必须支持 `--help`、`--json`、`--strict`，Level A 脚本另有 `--selfcheck`。
- `assets/` 只放可复用模板，不放一次性产物。

## 平台操作纪律

- 飞书/Lark 默认 `--as user`；企微先完成 `wecomcli-shared`；腾讯会议登录态报错才处理 auth。
- 坐标解析失败、多候选未消歧、越权请求、不可逆操作未确认 → 停止，不猜、不绕过。
- 不把密钥、Webhook 完整 URL 或个人信息写入 manifest、日志与交付物。
- 写操作后用另一条读命令回读，证据非空才算完成。

## 门禁

提交前依次运行（退出码均须为 0）：

```bash
S=/Users/hope/skills-repo/skills-repo-admin/skills/transform-superpower/scripts
python3 "$S/audit_architecture.py" --repo collaboration-platform-engineer --strict
python3 "$S/audit_readme_gates.py" --repo collaboration-platform-engineer --strict
python3 "$S/audit_link_integrity.py" --repo collaboration-platform-engineer --strict
```

## 不做

- 不做反检测、群控、刷量、绕过审批或风控的实现。
- 不把脚本 RC=0 当作平台写操作成功的证据。
- 不替用户做合规判断或生产割接。
