# AI Engineering Workflow

[English](README.md) · [快速体验](docs/quick-start.md) · [22 组提示词](docs/prompts.md) · [版本记录](CHANGELOG.md)

**目标 v1.0.0 · 候选版本** · [HillBridge/ai-engineering-workflow](https://github.com/HillBridge/ai-engineering-workflow)

昨天完成了一个需求，今天改了一个共享文件。昨天的验收还能用吗？这套 Codex 工作流把需求、任务、文件、评审和测试证据关联起来。再次打开项目时，可以查出哪些结论已过期，哪些任务还缺证据。

## 先跑一个例子

在仓库根目录使用 Python 3.11 或更新版本执行以下命令。无需安装到个人目录。

```bash
python3 -B scripts/demo.py
```

[清单导入示例](examples/new-project/README.md) 会在临时目录运行两个测试，写入示例实现记录，列出两个待评角色，再改变一个声明文件。看到 `pending -> awaiting-peer (behavior, risk) -> stale` 表示旧证据已被识别为过期。演示没有启动 Agent。

## 安装与首次使用

从可信来源取得副本。发布后的仓库地址为 `https://github.com/HillBridge/ai-engineering-workflow.git`。先阅读 [全局规则](skills/global-guidance.md) 和 [安装脚本](skills/setup.py)，然后在仓库根目录执行。

```bash
python3 skills/setup.py install
python3 skills/setup.py check
python3 skills/setup.py version
```

安装范围是当前用户。13 个技能安装在 `~/.agents/skills/`。安装器在 `CODEX_HOME` 下的 `AGENTS.md` 追加一段带边界标记的规则，默认目录为 `~/.codex`。发现 Codex CLI 时还会查询两个临时项目的技能清单。缺少 CLI 时只检查文件。

在熟悉的项目中新开会话，复制下面这段话。

```text
$engineering-workflow
请只读检查当前项目。任选一个用户能看到的功能，从入口追到对应测试。
给出一条可能漏测的异常路径和可复现的验证办法。不要写文件或调用外部服务。
```

## 任务怎样推进

原则是按风险决定流程深度，每份验收证据都应能对应到实际检查的版本。

```mermaid
flowchart TD
    A[核对项目和授权范围] --> B{只读任务}
    B -->|是| C[报告结论与缺口]
    B -->|否| D{跨模块或高风险}
    D -->|是| E[规格和任务依赖]
    E --> F[分批实现]
    D -->|否| F
    F --> G{要求独立评审}
    G -->|是| H[两位独立评审者]
    G -->|否| I[按风险复核]
    H --> J[测试与已声明的专项]
    I --> J
    J -->|失败| F
    J -->|缺证| K[列出未验证项]
    J -->|通过| L[报告交付结果]
```

| 模式 | 例子 | 交付依据 |
| --- | --- | --- |
| quick 快速 | 改一个提示文案 | 针对修改点直接验证 |
| standard 标准 | 现有表单接入接口 | 当次版本的复核及回归结果 |
| full 完整 | 跨模块新增功能 | 规格、计划、依赖、验收记录 |
| high-risk 高风险 | 权限、资金、数据迁移 | 增加异常用例、回退方案和对应专项 |

## 13 个技能

| 名称 | 职责 |
| --- | --- |
| [engineering-workflow](skills/engineering-workflow/SKILL.md) | 选择流程、风险级别和下一步 |
| [design-review](skills/design-review/SKILL.md) | 需求澄清与技术选型 |
| [spec-writing](skills/spec-writing/SKILL.md) | 规格、实施计划与任务依赖 |
| [project-resume](skills/project-resume/SKILL.md) | 跨会话恢复和失效检查 |
| [feature-development](skills/feature-development/SKILL.md) | 在授权范围实现功能 |
| [code-review](skills/code-review/SKILL.md) | 只读审查实现和回归 |
| [test-verification](skills/test-verification/SKILL.md) | 执行并解释验收证据 |
| [architecture-review](skills/architecture-review/SKILL.md) | 跨模块影响和恢复 |
| [financial-review](skills/financial-review/SKILL.md) | 金额、操作权限和重复请求 |
| [release-review](skills/release-review/SKILL.md) | 发布条件、灰度与回退 |
| [knowledge-capture](skills/knowledge-capture/SKILL.md) | 按证据记录项目经验 |
| [skill-evaluation](skills/skill-evaluation/SKILL.md) | 评估返工与流程效果 |
| [multi-agent-review](skills/multi-agent-review/SKILL.md) | 协调分工、交叉质询和独立复核 |

## 跨会话开发

- **规格驱动开发（SDD）**　完整任务在 `specs/<需求短名>/` 维护规格、计划、任务和验收历史。新会话可用 `$project-resume` 检查实际文件与旧证据。参见 [SDD 实操](docs/sdd.md)。
- **独立交叉评审**　用户明确要求且宿主允许时，两名未参与实现的评审者分别核查行为和风险，首轮不共享结论，第二轮交换反例。工具只校验回执，缺少真实评审者时保留待评。参见 [协作协议](docs/multi-agent.md)。
- **经验与评估**　只在明确授权时保存与当前有效测试关联的决策。复盘时看覆盖、返工和配对样本，缺失数据保留未知。参见 [使用流程](docs/workflow.md)。

## 测试与维护

```bash
python3 -B scripts/check_project.py
python3 -B scripts/test.py
# 可选，使用本机真实 Codex CLI 与临时用户目录
python3 -B scripts/probe_codex.py
```

离线回归需要 Node.js 22 运行 TAP 样例。自动化配置覆盖 macOS、Linux。是否已经在托管环境跑过，需核查具体提交的 Actions 结果。独立评审另行验收。

切到已审阅版本后运行 `python3 skills/setup.py upgrade`。卸载用匹配版本的 `python3 skills/setup.py uninstall`。如有个人改动，请保留并比较差异后再处理。

## 已知限制

版本检查只覆盖任务声明的文件和记录。原生 Windows 缺少记录写入依赖的 Unix 文件锁，WSL 仍待实测。不同项目的本地指引和宿主权限可能影响执行。尚未选择开源许可证。

[安装与升级](docs/installation.md) · [架构](docs/architecture.md) · [技能依赖](docs/skills.md) · [常见问题](docs/faq.md) · [排错](docs/troubleshooting.md) · [贡献与发布](CONTRIBUTING.md)
