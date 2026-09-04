# Missing Semester IAP 2026 Selected Exercises

本文件维护个人练习入口、考察点和研究连接，不复制官方 exercises 全文。官方材料采用 CC BY-NC-SA 4.0；本仓库优先链接官方来源，并记录自己的实验过程、错误、复盘和后续问题。

## Lecture 1

### Official Exercise Source

- Lecture 1 official notes and exercises: <https://missing.csail.mit.edu/2026/course-shell/>
- Official GitHub source: <https://github.com/missing-semester/missing-semester/blob/master/_2026/course-shell.md>

### Required

本轮不复制官方 exercises 全文。Lecture 1 的个人练习入口优先覆盖以下官方练习点：

- Unix shell / `SHELL`；
- `ls -l`；
- glob；
- quoting；
- stdin / stdout / stderr；
- exit status / `&&` / `||`；
- why `cd` is builtin；
- shell script；
- executable permission；
- `set -x`；
- command substitution；
- pipes；
- `find` + `xargs`；
- `curl`；
- `jq`；
- `awk`。

下面按 Core、Practice 和 Research Workflow 三类推进。不要追求第一次学习当天全部完成；优先通过小实验建立 mental model。

### Core

这些练习直接服务 shell mental model，优先完成。

| Topic | Why it matters | Status | Notes |
| --- | --- | --- | --- |
| Unix shell / `SHELL` | 确认当前交互环境，区分 Bash、Zsh、PowerShell 和课程要求的 Unix shell | Not started | 在 WSL 或 Linux 中完成；不要把 PowerShell 当作课程练习 shell |
| `ls -l` | 观察 permissions、owner、size、mtime 等 filesystem metadata | Not started | 重点理解 executable permission，不只看文件名 |
| Quoting | 理解 whitespace、single quotes、double quotes、ANSI quotes 与 argument parsing | Not started | 后续用实际命令比较 program 收到的参数 |
| stdin / stdout / stderr | 建立 stream 与 terminal / file / pipe 的区别 | Not started | 注意 stdout 不是“屏幕” |
| Redirection | 理解 `>`、`>>`、`<`、`2>`、`2>&1` 的数据流 | Not started | `>` 会覆盖文件，实验前使用临时目录 |
| Exit status / `&&` / `||` | 理解 shell control flow 基于 command success / failure | Not started | 记住 shell 中 exit code `0` 表示 success |
| Why `cd` is builtin | 理解 current working directory 是 shell process state | Not started | 连接 parent / child process model |
| Pipes | 理解 `A | B` 是 stdout 到 stdin 的 stream composition | Not started | 不把 pipe 简化成“顺序执行” |

### Practice

这些练习用于培养熟练度和操作手感。

| Topic | Why it matters | Status | Notes |
| --- | --- | --- | --- |
| Glob | 理解 shell expansion 如何生成 path arguments | Not started | 注意 quoting 会影响 glob 是否展开 |
| Shell script | 把交互命令固化为可重复执行的脚本 | Not started | 练习 shebang、参数、变量和 exit status |
| Executable permission | 理解 `chmod +x` 与 `./script.sh` 的执行模型 | Not started | 不把 permission 当作纯粹语法 |
| `set -x` | 观察 shell 展开后的执行轨迹，辅助 debug | Not started | 适合检查 quoting 和 variables |
| Command substitution | 理解 `$(command)` 如何把 stdout 放回命令行 | Not started | 注意输出中的换行和 whitespace |
| `find` + `xargs` | 连接 filesystem object selection 和 command invocation | Not started | 后续补充 whitespace-safe 用法 |

### Research Workflow

这些练习与真实研究流程直接相关，但不需要在第一次学习当天全部完成。

| Topic | Research connection | Status | Notes |
| --- | --- | --- | --- |
| `curl` | 下载数据、API 调试、获取远程资源 | Not started | 不执行不可信 `curl ... | bash` |
| `jq` | 处理 JSON logs、API responses、benchmark outputs | Not started | 适合结构化文本，不替代 Python 中复杂逻辑 |
| `awk` | 从 logs / CSV-like text 中抽取字段和聚合 | Not started | 复杂数据处理应考虑 Python |
| `grep` over logs | 快速筛选 metrics、errors、warnings | Not started | 注意 stderr 是否已进入日志文件 |
| `tee` for logging | 同时查看输出和保存训练日志 | Not started | 默认只捕获 stdout；stderr 需要显式处理 |

## Working Rule

每次练习记录四件事：

```text
command tried
      ↓
observed output
      ↓
mental model updated
      ↓
research workflow implication
```

不要只记录“命令能运行”。真正要记录的是：输入是什么、输出是什么、exit status 是什么、是否修改文件、失败时如何表现、能否安全组合到更大的研究流程中。
