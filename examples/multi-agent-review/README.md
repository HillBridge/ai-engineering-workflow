# 双人独立评审 · 先验证缺评处理

先从仓库根目录运行以下命令，返回 `pending` 和两个缺失的角色，预期退出 2。

```bash
python3 -B skills/engineering-workflow/scripts/sdd.py cross-check < examples/multi-agent-review/missing.json
```

下面的请求适用于具有真实委派能力的宿主。

```text
只读评审清单导入的同一份候选版本。让两个未参与实现的独立 Agent 分别审查。
行为评审看重复项、顺序和空行。风险评审看超大输入、异常元素和失败恢复。
首轮分开返回证据，再相互查找反例。由协调者复现有分歧的发现。
不能委派时保留待评，禁止写入项目或虚构意见。
```

真实回执要有 task、revision、round、role、reviewer、status、evidence。必须把样例标识替换为真实上下文，身份由协调者根据实际调用核对。详细要求见 [协议](../../skills/multi-agent-review/references/protocol.md)。
