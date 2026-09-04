# The Missing Semester of Your CS Education — IAP 2026

本目录维护 MIT Missing Semester IAP 2026 的学习笔记。它是仓库中的 Practical CS Tooling & Research Workflow Track，不属于数学主线。

## 1. Course Role

Missing Semester 的核心目标不是背诵 shell command，而是理解：

> 如何把计算机工具本身变成可组合、可自动化、可调试、可复现的研究基础设施。

对 ML / AI research 而言，一条真实工作流经常具有如下形态：

```text
dataset
   ↓
shell / scripts
   ↓
environment
   ↓
experiment
   ↓
logging
   ↓
debugging
   ↓
version control
   ↓
reproducible artifact
```

这个课程补齐的是其中的实践层：Unix / Linux command line、shell、development environment、debugging、Git、packaging、reproducibility、code quality、engineering communication，以及 2026 版本中贯穿课程的 AI-enhanced tooling 和第 7 讲的 Agentic Coding。

## 2. Why This Course Matters Here

当前仓库的数学主线负责回答：

```text
模型和数据的数学结构是什么？
```

Missing Semester 负责回答：

```text
如何可靠地操作、运行、调试和复现计算实验？
```

Research workflow connection：

用户目前已经具备一定 Python、数据库、数据分析和项目经验，但传统 CS 工具链和底层工作流需要更系统地补齐。后续研究阶段会频繁接触：

```bash
ssh
git
find
grep
rg
curl
python
pip
uv
conda
tmux
rsync
docker
pytest
nvidia-smi
```

这些工具并非全部来自 Lecture 1。它们在这里用于说明研究工作流的需求边界：远程 GPU server、Python/ML environment、Git/GitHub collaboration、benchmark、training logs、experiment automation、data processing、debugging/profiling、reproducible research pipeline 和 coding agents 都需要稳定的 command-line literacy。

## 3. Official IAP 2026 Syllabus

以下九讲来自官方 IAP 2026 lectures 页面。第三列是本仓库的学习角色，不是 MIT 官方课程描述。

| Lecture | Date | Official topic | Repository role | Status |
| --- | --- | --- | --- | --- |
| 1 | 2026-01-12 | Course Overview + Introduction to the Shell | 建立 terminal / shell / program / process / filesystem / streams / composition 的基础模型 | Notes complete; exercises pending |
| 2 | 2026-01-13 | Command-line Environment | 远程、持久、可恢复的命令行工作流入口 | Not started |
| 3 | 2026-01-14 | Development Environment and Tools | editor、开发工具与研究代码书写环境 | Not started |
| 4 | 2026-01-15 | Debugging and Profiling | 诊断失败、定位性能瓶颈和建立实验调试习惯 | Not started |
| 5 | 2026-01-16 | Version Control and Git | 历史记录、协作、可回滚研究过程 | Not started |
| 6 | 2026-01-20 | Packaging and Shipping Code | 环境、依赖、分发与可复现 artifact | Not started |
| 7 | 2026-01-21 | Agentic Coding | AI-assisted / agentic coding 的工作流、边界和协作方式 | Not started |
| 8 | 2026-01-22 | Beyond the Code | 工程沟通、协作、文档和代码之外的研究实践 | Not started |
| 9 | 2026-01-23 | Code Quality | testing、linting、CI、code review 与可靠实验工程 | Not started |

2026 版本的重要特征：AI-enabled / AI-enhanced tools 被融入整个课程，同时第 7 讲专门讨论 Agentic Coding。仓库记录必须保持这个事实，不把 2020 syllabus 当作 IAP 2026 syllabus。

## 4. Study Method

本课程不同于数学课程。每个 command 或工具优先按如下路径学习：

```text
Concept
→ command semantics
→ operating-system/process intuition
→ hands-on experiment
→ failure case
→ research workflow application
```

不要把笔记写成命令大全。每个 command 都优先回答：

- 它解决什么问题；
- 输入是什么；
- 输出是什么；
- exit status 是什么；
- 如何和其他程序组合；
- 它会不会修改文件；
- 有什么危险；
- 什么情况下应该用 Python 而不是继续写 Bash。

Host maintenance shell 与 course learning shell 要分开：

```text
Host maintenance shell:
PowerShell

Course learning shell:
Bash / Zsh under WSL or Linux
```

因此，Codex 在 Windows 下用 PowerShell 维护当前 Git 仓库是正常的；真正做课程 exercises 时，再使用 WSL 或 Linux 中的 Unix shell。

## 5. Official Resources

- Official course site: <https://missing.csail.mit.edu/>
- IAP 2026 lectures: <https://missing.csail.mit.edu/2026/>
- Lecture 1 official notes and exercises: <https://missing.csail.mit.edu/2026/course-shell/>
- Official GitHub source for Lecture 1: <https://github.com/missing-semester/missing-semester/blob/master/_2026/course-shell.md>
- Official YouTube recording for Lecture 1: <https://www.youtube.com/watch?v=MSgoeuMqUmU>
- Official YouTube playlist for IAP 2026: <https://www.youtube.com/playlist?list=PLyzOVJj3bHQunmnnTXrNbZnBaCA-ieK4L>

Copyright and attribution note：

官方 Missing Semester materials 使用 CC BY-NC-SA 4.0。这里的文件是基于官方材料重新组织的中文学习笔记，并加入本仓库特定的 research workflow connection；不逐段复制官方 notes，不把官方材料伪装成原创内容。

## 6. Relationship to Other Tracks

### 与 MIT 6.1200J

MIT 6.1200J 训练：

- proof；
- abstraction；
- discrete foundations；
- rigorous claims；
- induction、graphs、counting、discrete probability。

Missing Semester 训练：

- real-world computing tools；
- command-line work；
- Git and collaboration；
- debugging and profiling；
- reproducible artifacts；
- AI-assisted engineering workflows。

二者互补，不互相替代。6.1200J 让 claim 更严密；Missing Semester 让真实计算过程更可控。

### 与 MIT 18.06 / 18.065

线性代数和矩阵方法回答：

```text
模型和数据的数学结构是什么？
```

Missing Semester 回答：

```text
如何真正可靠地操作、运行、调试和复现实验？
```

18.06 / 18.065 是 mathematical foundations；Missing Semester 是 CS tooling foundations。它们共同服务后续 ML / AI research workflow。

### 与未来 Systems 课程

Missing Semester 不能替代：

- Computer Architecture；
- Operating Systems；
- Computer Networks；
- Distributed Systems。

但它会提供理解这些课程时非常重要的实际计算环境。Lecture 1 暴露出的 process、environment、file descriptor、permission、executable、filesystem 和 interpreter 等概念，只在本课程中建立操作直觉；完整机制留到未来 systems 课程深入。

## 7. Files

- [Course map](notes/00-course-map.md)
- [Lecture 1 — Course Overview + Introduction to the Shell](notes/01-course-overview-and-introduction-to-the-shell.md)
- [Selected exercises](exercises/selected-exercises.md)
