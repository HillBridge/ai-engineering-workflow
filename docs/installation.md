# 安装、版本与安全卸载

## 选择副本

优先使用已经核对来源和版本的工作副本。压缩包解压后进入含 `VERSION` 和 `skills/setup.py` 的目录。远程仓库首次推送成功后才可以用下面的方式获取源码。

```bash
git clone https://github.com/HillBridge/ai-engineering-workflow.git
cd ai-engineering-workflow
git remote -v
python3 -B skills/setup.py version
```

本项目的 Python 脚本使用标准库。建议 Python 3.11 或更新版本，使用 UTF-8。普通安装不需要 Node.js。离线完整回归使用 Node.js 22。使用当前用户权限。先检查 [全局规则](../skills/global-guidance.md)、[安装器](../skills/setup.py) 和 [安装清单](skills.md)。

## 支持范围

| 环境 | 现状 |
| --- | --- |
| macOS | 支持本地安装及目录锁，仍需验证本机 Codex 的实际识别 |
| Linux | 使用相同 POSIX 接口，已配置 CI，具体结果以相应提交的测试为准 |
| Windows 原生 | 未支持完整记录流程。SDD 写入和经验存储依赖 `fcntl.flock` |
| WSL | 待实测。在同一个 Linux 发行版内安装 Python、Codex 和工作流，使用 Linux 主目录与文件系统。Windows 宿主不会自动共享这个用户目录 |

[Python 文件锁说明](https://docs.python.org/3/library/fcntl.html) · [Codex 的用户级配置](https://learn.chatgpt.com/docs/customization/overview)

## 写入范围

| 位置 | 行为 |
| --- | --- |
| `~/.agents/skills/<名称>/` | 只安装清单指定的文件。已有同名文件内容一致时复用，卸载保留复用目录 |
| `$CODEX_HOME/AGENTS.md` | 默认位于 `~/.codex`，在原文后添加一块带标记的规则 |
| `$CODEX_HOME/engineering-workflow-install.json` | 保存版本、创建项、摘要和追加内容，用于升级及回退 |
| 项目中的 `specs/` | 安装器不会创建。只有实际执行受授权的规格或记录操作时才写入 |

`CODEX_HOME` 仅决定 Codex 指引和安装记录位置。隔离安装时必须同时隔离用户主目录。日常安装、升级和卸载应使用同一用户及同一 `CODEX_HOME`。带个人定制的配置请先自行备份，避免并发安装。

## 首次安装

```bash
python3 skills/setup.py install
python3 skills/setup.py check
python3 skills/setup.py version
```

成功安装后 `package` 和 `installed` 应相同。没有安装记录时 `installed` 为 `null`，旧记录没有版本字段时为 `unversioned`。没有记录不代表机器上没有手动安装的同名文件。版本命令只读记录，实际内容匹配请用 `check`。

重复安装不会追加第二份规则。发现非空 `AGENTS.override.md`、冲突的同名技能、指定根路径为符号链接、指引将超过 32 KiB 等情况时，先排查输出，不要直接删除个人配置。

CLI 可用时，安装器在两个临时项目里通过本地注册表检查每个技能是否启用、唯一、属于 user 且路径匹配。不调用模型。缺少 CLI 时只验证文件。需要单独验收运行时可执行 `python3 -B scripts/probe_codex.py`。找不到 CLI 会退出 2。

## 升级

先记录原版本和工作区状态。使用版本控制时，检查新版本的安装器及规则，确认更新来源，切换到目标提交后再执行。

```bash
python3 skills/setup.py upgrade
python3 skills/setup.py check
python3 skills/setup.py version
```

没有安装记录时 `upgrade` 会走首次安装。已有的受管目录需与上次记录的摘要一致。旧版迁移仅接受可以识别的历史指引及受管副本。用户自己提供的同名目录不会被接管。升级检查失败时恢复替换前的受管文件和规则。突然断电、进程被强制终止、外部同时修改文件不在自动回滚保证内。

## 卸载

保留安装版本的源码，在对应版本运行 `python3 skills/setup.py uninstall`。若没有安装记录，命令不做删除。检测到个人修改、新增文件或指引冲突时先保留差异。卸载不会删除业务项目的规格与测试记录。详见 [排错](troubleshooting.md)。
