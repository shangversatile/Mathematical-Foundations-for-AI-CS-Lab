# Mathematical Foundations for AI / CS Lab

这个仓库是一个长期维护的数学与 AI/CS 基础学习实验室。它不是课程摘要仓库，也不是作业答案库；核心目标是把线性代数、矩阵方法、计算直觉和研究问题连接起来，逐步服务于真实动态系统中的表示与机制学习。

长期研究方向：

```text
Representation and Mechanism Learning in Real-World Dynamic Systems
```

重点支撑的研究主题包括 representation learning、dynamic systems、time-series、spatiotemporal modeling、graph methods、representation drift 和 reliable AI。

## Current Mainline

当前课程主线与支持文档包括两门 linear algebra / matrix methods 课程，以及 MIT 6.1200J course documentation。工具链能力单独维护为 CS Tooling & Research Workflow Track，不改变数学主线定位。

| Course Documentation | Role | Status / Weight |
| --- | --- | --- |
| MIT 18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning | 主课程，用来连接矩阵方法与数据、信号、机器学习 | 70%-80% |
| MIT 18.06 Linear Algebra | 查漏补缺，不按完整讲次重刷 | 20%-30% |
| MIT 6.1200J Mathematics for Computer Science | course documentation for proof/discrete mathematics，支撑严密陈述、proof patterns、induction、graphs、counting 和 discrete probability | Support track |

18.065 是当前矩阵方法主线。18.06 负责补齐 subspaces、orthogonality、least squares、eigenvalues、positive definite matrices、SVD 等基础缺口。MIT 6.1200J course documentation 与两门线代相关课程一起维护在 `courses/` 下，用来支撑 proof maturity、formal modeling 和 reliable AI 所需的离散推理能力。

`courses/Probability-Upgrade-Track/` 是后续 probability 基础轨道，不作为当前主线课程。

## CS Tooling & Research Workflow Track

### The Missing Semester of Your CS Education — IAP 2026

[The Missing Semester of Your CS Education — IAP 2026](courses/MIT-Missing-Semester-IAP-2026/README.md) 负责补齐传统 CS 教育中经常被默认、但对真实开发和研究极其重要的工具能力，包括：

- Unix shell；
- command-line environment；
- development tools；
- debugging and profiling；
- Git；
- packaging and reproducibility；
- agentic coding；
- engineering communication；
- code quality。

它不是数学主线，也不是 operating systems、computer architecture 或完整 software engineering 课程。它服务于后续 ML / AI research workflow：在 Linux GPU server、Python/ML environment、Git/GitHub、benchmark、training logs、batch data processing、experiment automation、debugging/profiling、reproducible research pipeline 和 coding agents 中建立可组合、可调试、可复现的实践基础。

## Workflow

每个主题按以下流程推进：

1. 看官方视频或阅读材料。
2. 通过交互提问澄清定义、几何图像和计算意义。
3. 更新对应主题笔记，而不是为每讲创建空文件。
4. 更新集中式 concept card。
5. 完成精选习题或自检题，记录考察点与推导。
6. 建立研究连接，区分课程事实、数学基础、研究连接和进一步推断。
7. 对工具链课程，优先记录 command semantics、input/output、exit status、是否修改文件、组合方式、失败模式，以及何时应该从 shell 迁移到 Python。

## Repository Map

Courses:

- [Courses index](courses/README.md)
- [MIT 18.06 Linear Algebra](courses/MIT-18.06-Linear-Algebra/README.md)
- [MIT 18.065 Matrix Methods](courses/MIT-18.065-Matrix-Methods/README.md)
- [MIT 6.1200J proof/discrete support track](courses/MIT-6.1200J-Mathematics-for-Computer-Science/README.md)
- [Probability upgrade track](courses/Probability-Upgrade-Track/README.md)
- [MIT Missing Semester IAP 2026 CS tooling track](courses/MIT-Missing-Semester-IAP-2026/README.md)

Compact structure:

```text
courses/
├── MIT-18.06-Linear-Algebra/
├── MIT-18.065-Matrix-Methods/
├── MIT-6.1200J-Mathematics-for-Computer-Science/
├── Probability-Upgrade-Track/
└── MIT-Missing-Semester-IAP-2026/
```

Projects and templates:

- [Matrix Methods for Representation Learning](projects/matrix-methods-for-representation-learning/README.md)
- [Templates](templates/lecture-note-template.md)
- [Academic integrity note](templates/academic-integrity-note.md)

## Current Stage

当前阶段：数学主线结构已完成初始整理。学习建议从 18.065 Lecture 1 开始，同时用 18.06 的 subspaces、projection、least squares 和 SVD 模块做定点补课。工具链侧新增 Missing Semester IAP 2026，Lecture 1：Course Overview + Introduction to the Shell 的主笔记已完成，练习待真实动手推进；不为后续讲次提前创建空壳笔记。

## Formula Style

行内公式使用 `$...$`，并在中文或英文文本两侧保留自然空格，例如矩阵 $A\in\mathbb{R}^{m\times n}$ 表示一个线性映射。块级公式优先使用独占行的 `$$`：

$$
A = U\Sigma V^T
$$

不要使用反斜杠圆括号或反斜杠方括号作为公式定界符。复杂推导不要放入 Markdown 表格；如 GitHub 对复杂公式渲染不稳定，再考虑使用 fenced `math` block。详细写法以 [lecture note template](templates/lecture-note-template.md) 为准。

## Academic Integrity

本仓库不公开完整官方作业答案，不复制学生答案，不把课程材料伪装成原创内容。习题文件只记录个人尝试、考察点、推导策略、常见错误和研究连接。
