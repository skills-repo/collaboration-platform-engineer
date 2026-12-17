# 交付与验证框架

> 「命令跑过了」不等于「任务完成了」。本文件定义三层验证、证据字段和门禁口径。

## 一、三层验证

| 层 | 名称 | 做什么 | 通过标准 |
|----|------|--------|---------|
| L1 | 结构校验 | 参数、坐标、字段 schema、身份、权限前置检查 | 全部有值且来源可追溯 |
| L2 | 回读验证 | 用读命令取回刚写入的对象/权限/消息状态 | 与预期一致，不以 exit code 代替 |
| L3 | 真实环境固定数据验证 | 在真实平台用一组固定输入端到端跑通（广域/不可逆动作需授权） | 结果可复现，失败可解释 |

可逆单条写至少 L1+L2；批量/跨平台/权限变更必须 L3 或有用户明确豁免说明。

## 二、manifest 最小字段

```json
{
  "platform": "lark | wecom | tmeet",
  "operation": "read | write | permission_change",
  "target": {"type": "base | doc | chat | meeting | record", "id": "..."},
  "identity": {"type": "user | bot | app", "source": "whoami | auth status | --as"},
  "change_summary": "...",
  "rollback_plan": "...",
  "known_unknowns": [],
  "verifications": {
    "l1_structure": {"status": "done", "evidence": "..."},
    "l2_readback": {"status": "done", "evidence": "..."},
    "l3_live": {"status": "done", "evidence": "..."}
  }
}
```

模板见 [../assets/operation-manifest.example.json](../assets/operation-manifest.example.json)，权限审阅模板见
[../assets/permission-review.example.json](../assets/permission-review.example.json)。

## 三、门禁口径

```bash
python3 ../scripts/collab_manifest_gate.py --input ../assets/operation-manifest.example.json --strict --json
python3 ../scripts/credential_scan.py --input ../assets/operation-manifest.example.json --strict --json
python3 ../scripts/collab_manifest_gate.py --selfcheck --json
```

- `collab_manifest_gate.py` 检查必填字段、状态枚举、skip_reason 合法性、写操作的回滚与 evidence、三层验证证据非空。
- `credential_scan.py` 只做**候选发现**：疑似密钥/Webhook/Plain token；发现后需人工确认与轮换，不自动判定泄露。
- 两个脚本都不连平台、不替用户执行写操作、不给合规结论。

## 四、回滚与交接

- 可逆写：记录原值，回滚优先「改回原值」而非「删除新对象」。
- 不可逆写：不提供伪回滚；在 manifest 里写清 `irreversible: true` 与已获得的确认。
- 交接时输出：做了什么 / 坐标 / 证据 / 未做项 / 需要人工跟进的审批。

## 五、禁止事项

- 不把未验证的写操作标成 done。
- 不把密钥、Webhook 完整 URL、他人隐私字段写进证据。
- 不用「脚本 RC=0」代替真实平台回读。
