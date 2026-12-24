# 按风险推进工作

先说清楚结束点。只读分析、设计、计划、查进度、评审和测试可以单独完成。实施授权不自动扩大到提交、推送、发布或真实资金操作。

| 模式 | 触发依据 | 复核方式 |
| --- | --- | --- |
| quick | 局部、可逆、行为明确 | 最小直接检查，例如键盘仍能激活按钮 |
| standard | 常规联调、普通功能、范围明确的修复 | 按当前版本复核，再跑指定检查 |
| full | 跨模块、有依赖、需要恢复，或明确要求完整 SDD | 规格建档、按批实现、逐任务验收 |
| high-risk | 金额、权限、数据丢失或困难回退 | 正常与 failure 用例、回退和必要专项 |

## 只读检查路由

在仓库根目录运行下面两个例子。第一个应该要求只读交叉评审，第二个应该进入高风险规格阶段。

```bash
route=skills/engineering-workflow/scripts/next_step.py
echo '{"mode":"review","cross_review":true}' | python3 -B "$route"
echo '{"mode":"standard","reviews":["financial"]}' | python3 -B "$route"
```

脚本接受明确的 JSON。理解自然语言、选取正确的输入以及执行下一步由 Codex 会话负责。`mode=auto` 搭配 `size=local/standard/complex`。要求交叉评审的实施任务至少进入完整模式。单独只读评审不创建规格。

## 最小交付记录

记录目标、依据、受影响文件、反例、实测命令与结果、未覆盖项及回退方式。普通实现先取得版本，再复核，最后验证。缺少证据时指出缺口。确认缺陷时修复后新开一轮。若只有评审授权，报告到此结束。

## 复盘和评估

从业务项目根目录执行以下只读检查。将 `import-items` 换成实际短名。

```bash
wf="$HOME/.agents/skills"
python3 -B "$wf/knowledge-capture/scripts/knowledge.py" list import-items
python3 -B "$wf/skill-evaluation/scripts/evaluate.py" report import-items
```

明确要求保存经验后，根据 [知识记录格式](../skills/knowledge-capture/SKILL.md) 关联当前 verified 任务、验收用例和版本。旧决策用 supersedes 建立替代关系。拒绝粘贴身份信息、凭证或原始日志。内置筛查只能识别部分格式。

效果评估区分当前验收和历史首次复核。对比新旧流程时固定起始版本、任务、观察周期和通过条件。对同一任务提供两侧的真实用时、人工介入、消耗、回归数，缺测字段省略。`compare` 返回每个指标的配对样本数和差值。详见 [配对输入格式](../skills/skill-evaluation/SKILL.md)。
