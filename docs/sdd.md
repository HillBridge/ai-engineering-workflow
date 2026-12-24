# SDD 实操手册

规格驱动开发把用户可观察的行为变成验收条件。每条需求至少有一项任务，每项任务列出负责的文件、检查和前置依赖。先试 [临时演示](../examples/new-project/README.md)，再在明确授权的项目建档。

## 建立和恢复

在业务仓库根目录执行。`init` 会写入四个文件，已存在的同名规格不会被覆盖。仅查看进度时直接用 `resume`。

```bash
sdd="$HOME/.agents/skills/engineering-workflow/scripts/sdd.py"
python3 -B "$sdd" init import-items --mode full
```

| 文件 | 内容与约束 |
| --- | --- |
| `specs/import-items/spec.md` | 公共约束在首条需求之前。用 `## REQ-001 标题` 定义行为，正文包含验收条件和反例 |
| `plan.md` | 可信来源、取舍、依赖、验证和回退。高风险模式要求 `## 回退` |
| `tasks.md` | 保留一个 JSON 代码块。每项声明唯一编号、关联需求、前置、文件和检查。高风险至少两项检查，必须包含 `failure` |
| `verification.md` | 由记录器维护，包含表格和 JSONL。不要手填通过结果 |

填写全部占位符。可对照 [任务示例](../examples/new-project/tasks.md)。每个 `files` 条目都应为项目内具体的相对文件路径。不能使用通配符、链接、绝对路径、上级路径或目录。列入真实影响结果的共享契约、测试和配置。

```bash
python3 -B "$sdd" resume import-items
python3 -B "$sdd" dispatch import-items --limit 2
```

## 从任务到验收

1. 记录 `resume` 返回的 `revision`。工作中或受阻时记录 `working` 或 `blocked`，证据写明恢复条件。实施完成后重新获取当下版本。
2. 使用 `record import-items TASK-001`，每次从标准输入接收一个 JSON 对象。实现记录的 `kind` 为 `implemented`。如要求独立复核，提供 `authors` 并按 [交叉评审](multi-agent.md) 收齐真实回执。
3. 普通复核使用 `review`。通过后为每个检查记录真实 `exit_code`、结果和脱敏证据。报告解析器支持 `node-tap` 和 `go-json`。不得将空报告、跳过、部分结果或编译通过写成业务验收成功。
4. 对声明的专项按 architecture、financial、release 的顺序登记 `gate`。资金专项使用 high-risk。发布专项只能属于依赖其余所有任务的最后一项。
5. 再次执行 `resume`。核对 `state`、`next_task`、`changed` 和实际差异。恢复路径或实现变化可能使记录过期。规格修订保留需求编号，必要时通过 retired 显式说明任务退役原因。

可直接参考 [完整 JSON 输入与检查格式](../skills/engineering-workflow/references/records.md)。下面的写入示例只适用于非交叉评审任务，先替换为刚刚核实的事实。

```bash
python3 -B "$sdd" record import-items TASK-001 <<'JSON'
{"kind":"implemented","revision":"替换为当前任务版本","evidence":"替换为实际文件、实现范围、未覆盖项"}
JSON
```

## 常见状态

| 状态 | 操作 |
| --- | --- |
| pending / waiting | 核查前置，已就绪后分配 |
| working / blocked | 查明在途工作、缺失输入和责任人 |
| stale | 核对变化后按新版本重新交接 |
| implemented / awaiting-peer | 普通复核或补齐两位真实评审者 |
| reviewed / awaiting-review | 运行必测项或补充已声明专项 |
| incomplete / rework | 补证或修复。返工从实现记录重新开始 |
| verified | 当时记录的判据满足，仍需核对未列入的依赖与发布授权 |
