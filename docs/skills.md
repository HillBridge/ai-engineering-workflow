# 按任务选择技能

日常使用直接描述目标、修改权限和验收条件。需要限定流程时，在名称前加 `$`。各技能的实际入口和脚本与安装器一起维护。

| 名称 | 负责的工作 | 交接和限制 |
| --- | --- | --- |
| [engineering-workflow](../skills/engineering-workflow/SKILL.md) | 决定读写边界与 quick、standard、full、high-risk 模式 | 按实际情况交给规格、实现、复核或验证。附带 SDD 和专项校验脚本。 |
| [design-review](../skills/design-review/SKILL.md) | 业务目标、不可破坏的行为、选项与反例 | 只输出设计。采纳后交给 spec-writing。 |
| [spec-writing](../skills/spec-writing/SKILL.md) | 将 REQ 编号绑定 TASK、实际文件、前置条件和检查项 | 模板由 sdd.py init 读取。草稿填完后用 resume。 |
| [project-resume](../skills/project-resume/SKILL.md) | 有多个规格时按短名恢复，检查改动和阻塞 | 从项目根目录读取 sdd.py resume，不自动开始编码。 |
| [feature-development](../skills/feature-development/SKILL.md) | 根据契约和验收条件做最小修改，按目标和风险验证 | 按任务规模交回变更和验证证据；需要同版复核时重新取版本。 |
| [code-review](../skills/code-review/SKILL.md) | 检查差异与需求，给出可复现的行为影响 | 普通任务进入测试或返工。独立双评使用另一条路径。 |
| [test-verification](../skills/test-verification/SKILL.md) | 记录命令、通过项、失败、跳过及未覆盖部分 | summarize.py 支持 Node TAP 和 Go JSON，其他工具按实际结果记录。 |
| [architecture-review](../skills/architecture-review/SKILL.md) | 边界、兼容、隔离和恢复案例 | 专项标识 architecture，在常规验收通过后检查。 |
| [financial-review](../skills/financial-review/SKILL.md) | 核对金额、权限、幂等、状态、对账和隐私 | 专项标识 financial，实施需 high-risk，模拟响应不能证明账务结果。 |
| [release-review](../skills/release-review/SKILL.md) | 核对候选版本、验收、停止条件和回退 | 专项标识 release，依赖所有上游任务，只给建议。 |
| [knowledge-capture](../skills/knowledge-capture/SKILL.md) | 列出或经明确授权记录项目经验 | knowledge.py 复用 SDD 状态，仅当前已验收证据可入库。 |
| [skill-evaluation](../skills/skill-evaluation/SKILL.md) | 查看验收覆盖、返工和实测样本 | evaluate.py 复用 SDD 状态，缺少样本或分母为零时保留未知。 |
| [multi-agent-review](../skills/multi-agent-review/SKILL.md) | 相同任务、版本、轮次，两名未参与实现的评审者 | dispatch 只计算候选，真实委派由宿主完成。cross-check 校验回执。 |

## 运行时依赖

安装时保留兄弟目录。`sdd.py` 导入同目录的 `next_step.py`、`collaboration.py`、`gates.py`，从 `spec-writing/assets` 读取三个模板。`knowledge.py` 和 `evaluate.py` 均读取同一套 SDD 模块。`summarize.py` 可单独解析日志，工作流协调器读取其输出。

实际调度取决于宿主能力。设置 `cross_review` 会影响记录的通过条件，无法凭此启用委派。[完整示例](../examples/multi-agent-review/README.md) 说明如何核对双方意见。
