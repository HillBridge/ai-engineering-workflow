# AI Engineering Workflow

[简体中文](README.zh-CN.md) · [Try a local example](examples/new-project/README.md) · [22 prompts](docs/prompts.md) · [Change history](CHANGELOG.md) · [AI 研发工作手册（快速打开）](https://hillbridge.github.io/ai-engineering-workflow/docs/ai-engineering-handbook.html)

**Target v1.0.0 · Release candidate** · [HillBridge/ai-engineering-workflow](https://github.com/HillBridge/ai-engineering-workflow)

What should still be true after a change? Which tests proved it? Has the code changed since the review? This project helps a Codex user answer those questions across sessions. It packages 13 skills, a user guidance block, project-local records and Python checks. The skills and detailed playbooks use Simplified Chinese. The installed guidance defaults to Chinese replies. Ask for a different language in your prompt.

## Try it without installing

From a local copy on macOS or Linux with Python 3.11 or newer, run the two example tests and a temporary handoff.

```bash
python3 -B scripts/demo.py
```

The sample importer keeps the first occurrence of each item. The recorder asks for two independent opinions, then sees an edit to a declared file. Expect `pending -> awaiting-peer (behavior, risk) -> stale`. No network, agent, or account is needed for the demo.

## Install for one user

Review [the instructions](skills/global-guidance.md) and [installer](skills/setup.py) first. From the repository root run the following commands. Once published, the clone URL is `https://github.com/HillBridge/ai-engineering-workflow.git`.

```bash
python3 skills/setup.py install
python3 skills/setup.py check
python3 skills/setup.py version
```

Skills go to `~/.agents/skills/`. One marked block is appended to `AGENTS.md` in `CODEX_HOME` (default `~/.codex`). The installer keeps an ownership record there. A local Codex CLI enables an additional registry check in two temporary projects. Without it, a successful file check leaves runtime discovery unverified.

Open a fresh Codex session in a project you know. Try this read-only request.

```text
$engineering-workflow
Read the current repository. Pick one user-visible behavior and trace it to its test.
Explain what could still go wrong and give one reproducible check. Reply in English.
Do not write files or run external services.
```

## How work proceeds

Keep small changes small. Give work that spans sessions a stable requirement, an owner and a test. Bind each review and check to the revision it examined.

```mermaid
flowchart TD
    A[Scope and permission] --> B{Read only?}
    B -->|Yes| C[Findings and limits]
    B -->|No| D{Complex or high risk?}
    D -->|Yes| E[Specification and task graph]
    E --> F[Implement a batch]
    D -->|No| F
    F --> G{Independent review requested?}
    G -->|Yes| H[Two fresh reviews]
    G -->|No| I[Proportionate review]
    H --> J[Checks and declared specialist reviews]
    I --> J
    J -->|Failure| F
    J -->|Missing evidence| K[Report the gap]
    J -->|Verified| L[Report results]
```

| Mode | Example | Evidence |
| --- | --- | --- |
| quick | Change a label | Direct check of the affected path |
| standard | Connect an existing form | Review and checks for the current change |
| full | Coordinate several modules | Requirement IDs, plan, dependencies, verification history |
| high-risk | Permissions, billing, destructive migrations | Full records, failure case, rollback and relevant specialist checks |

## Skill directory

| Skill | Purpose |
| --- | --- |
| [engineering-workflow](skills/engineering-workflow/SKILL.md) | Choose scope, risk and the next step |
| [design-review](skills/design-review/SKILL.md) | Clarify requirements and compare designs |
| [spec-writing](skills/spec-writing/SKILL.md) | Write requirements, plans and tasks |
| [project-resume](skills/project-resume/SKILL.md) | Resume work and flag stale evidence |
| [feature-development](skills/feature-development/SKILL.md) | Implement a scoped change |
| [code-review](skills/code-review/SKILL.md) | Review implementation and regressions |
| [test-verification](skills/test-verification/SKILL.md) | Verify acceptance with test evidence |
| [architecture-review](skills/architecture-review/SKILL.md) | Examine dependencies and recovery |
| [financial-review](skills/financial-review/SKILL.md) | Check amounts, authorization and retries |
| [release-review](skills/release-review/SKILL.md) | Assess rollout and rollback readiness |
| [knowledge-capture](skills/knowledge-capture/SKILL.md) | Keep evidence-backed project decisions |
| [skill-evaluation](skills/skill-evaluation/SKILL.md) | Measure rework and compare paired observations |
| [multi-agent-review](skills/multi-agent-review/SKILL.md) | Coordinate independent reviews |

## Working across sessions

- **Specification-driven development (SDD).** Ask for an implementation with a named specification. The [recorder](skills/engineering-workflow/references/records.md) can create `specs/<slug>/` with a spec, plan, task graph and verification history. Review drafts before relying on them. Use `$project-resume` when reopening the same project.
- **Independent review.** Ask for two real reviewers on the same revision. One examines behavior and one examines risk. The coordinator cross-checks counterexamples. The [protocol](skills/multi-agent-review/references/protocol.md) validates records. It cannot create an agent, verify identity or establish the truth of a claim.
- **Learning.** Save a decision only on request, with its supporting verified check. Read project history and compare paired measurements with the [evaluation guide](skills/skill-evaluation/SKILL.md). Missing measurements stay unknown.

## Verify and maintain

```bash
python3 -B scripts/check_project.py
python3 -B scripts/test.py
# Optional real Codex CLI registry probe in a temporary profile
python3 -B scripts/probe_codex.py
```

The offline suite needs Node.js 22 for its TAP example. CI is configured for macOS and Linux. Registry discovery, independent review and hosted CI runs are separate results. See [validation and release rules](CONTRIBUTING.md).

After checking out a reviewed update, run `python3 skills/setup.py upgrade`. Use `python3 skills/setup.py uninstall` from the installed version to remove its managed files. If local changes are detected, preserve them and compare the files before retrying.

## Limits

Only declared files and recorded evidence participate in revision checks. Native Windows lacks the Unix file locks used for writing records. WSL is an unverified option. Repository instructions, permissions and tool availability can change observed behavior. Check an actual project after installation. No license has been selected.

[Installation](docs/installation.md) · [First task](docs/quick-start.md) · [Architecture](docs/architecture.md) · [Modes](docs/workflow.md) · [Skill map](docs/skills.md) · [SDD](docs/sdd.md) · [Review](docs/multi-agent.md) · [FAQ](docs/faq.md) · [Troubleshooting](docs/troubleshooting.md)
