# Missing Semester IAP 2026 Course Map

这个文件把官方 IAP 2026 的九讲映射到本仓库的学习目标。第一列是官方 lecture；第二列是 practical capability；第三列是本仓库的 research connection，不是 MIT 官方课程描述。

## 1. Three-Layer Map

```text
Official lecture
      ↓
Practical capability
      ↓
Research capability
```

| Lecture | Official topic | Practical capability | Research connection | Status |
| --- | --- | --- | --- | --- |
| 2026-01-12 | Course Overview + Introduction to the Shell | program composition, filesystem navigation, streams, redirection, pipes, shell scripting basics | dataset / experiment automation, log capture, command-line literacy for research infrastructure | Notes complete; exercises pending |
| 2026-01-13 | Command-line Environment | remote and persistent workflows, terminal multiplexing, sessions, job control | GPU servers, long-running training jobs, recoverable experiments | Not started |
| 2026-01-14 | Development Environment and Tools | editor, language tooling, navigation, build/test loops | research coding speed, code reading, implementation iteration | Not started |
| 2026-01-15 | Debugging and Profiling | diagnose failures, inspect runtime behavior, measure bottlenecks | ML debugging, slow experiment diagnosis, memory/performance investigation | Not started |
| 2026-01-16 | Version Control and Git | history, branching, collaboration, rollback | research reproducibility, paper artifact traceability, collaborative repositories | Not started |
| 2026-01-20 | Packaging and Shipping Code | dependencies, packaging, release, executable artifacts | reproducible research environments and reusable experiment tools | Not started |
| 2026-01-21 | Agentic Coding | AI-assisted / agentic coding workflow | human-agent research workflow, review boundaries, shell-mediated environment interaction | Not started |
| 2026-01-22 | Beyond the Code | communication, collaboration, engineering habits outside source code | research collaboration, lab communication, documentation, handoff quality | Not started |
| 2026-01-23 | Code Quality | testing, linting, CI, review, maintainability | reliable experiments, benchmark trustworthiness, long-term research code health | Not started |

## 2. Repository Boundary

Missing Semester 是 Practical CS Tooling & Research Workflow Track。它不改变本仓库已有结构：

```text
Mathematical foundations
        +
CS tooling foundations
        +
ML / research workflow
```

其中：

- MIT 18.065：Matrix Methods 主线；
- MIT 18.06：Linear Algebra 定点补充；
- MIT 6.1200J：preserved proof / discrete foundation track；
- Probability Upgrade Track：后续概率强化；
- Missing Semester IAP 2026：Practical CS Tooling & Research Workflow Track。

## 3. Learning Order

本课程按真实学习推进，不提前创建后续空壳笔记。

当前只维护：

- [Lecture 1 — Course Overview + Introduction to the Shell](01-course-overview-and-introduction-to-the-shell.md)
- [Lecture 1 selected exercises](../exercises/selected-exercises.md)

后续只有在完成对应 lecture 学习、提问、练习和复盘后，才创建对应笔记。

## 4. Main Research Thread

后续可靠时空预测实验的工具链路径大致是：

```text
remote GPU server
       ↓
SSH
       ↓
project directory
       ↓
activate environment
       ↓
launch experiment
       ↓
redirect / tee logs
       ↓
grep metrics
       ↓
aggregate results
       ↓
git commit
```

Lecture 1 只覆盖这条链中的基础部分：

```text
filesystem
commands
streams
pipes
basic scripts
```

SSH、persistent sessions、editor tooling、environment management、debugging、Git、packaging 和 code quality 留给后续讲次。
