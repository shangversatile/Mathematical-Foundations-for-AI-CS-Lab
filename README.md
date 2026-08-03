# Mathematical Foundations for AI / CS Lab

这个仓库是一个长期维护的数学与 AI/CS 基础学习实验室。它不是课程摘要仓库，也不是作业答案库；核心目标是把线性代数、矩阵方法、计算直觉和研究问题连接起来，逐步服务于真实动态系统中的表示与机制学习。

长期研究方向：

```text
Representation and Mechanism Learning in Real-World Dynamic Systems
```

重点支撑的研究主题包括 representation learning、dynamic systems、time-series、spatiotemporal modeling、graph methods、representation drift 和 reliable AI。

## Current Mainline

当前课程主线是两门 MIT 课程：

| Course | Role | Learning Weight |
| --- | --- | --- |
| MIT 18.06 Linear Algebra | 查漏补缺，不按完整讲次重刷 | 20%-30% |
| MIT 18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning | 主课程，用来连接矩阵方法与数据、信号、机器学习 | 70%-80% |

18.06 负责补齐 subspaces、orthogonality、least squares、eigenvalues、positive definite matrices、SVD 等基础缺口。18.065 是当前主线，围绕 SVD/PCA、low-rank structure、optimization、statistics、signal processing、graphs 和 deep learning 中的 matrix methods 展开。

已有的 `courses/MIT-6.1200J-Mathematics-for-Computer-Science/` 和 `courses/Probability-Upgrade-Track/` 保留为早期 proof/discrete mathematics 与后续 probability 基础轨道，不再作为当前线性代数主线。所有课程型学习轨道统一放在 `courses/` 下。

## Workflow

每个主题按以下流程推进：

1. 看官方视频或阅读材料。
2. 通过交互提问澄清定义、几何图像和计算意义。
3. 更新对应主题笔记，而不是为每讲创建空文件。
4. 更新集中式 concept card。
5. 完成精选习题或自检题，记录考察点与推导。
6. 建立研究连接，区分课程事实、数学基础、研究连接和进一步推断。

## Repository Map

Courses:

- [Courses index](courses/README.md)
- [MIT 18.06 Linear Algebra](courses/MIT-18.06-Linear-Algebra/README.md)
- [MIT 18.065 Matrix Methods](courses/MIT-18.065-Matrix-Methods/README.md)
- [MIT 6.1200J preserved track](courses/MIT-6.1200J-Mathematics-for-Computer-Science/README.md)
- [Probability upgrade track](courses/Probability-Upgrade-Track/README.md)

Projects and templates:

- [Matrix Methods for Representation Learning](projects/matrix-methods-for-representation-learning/README.md)
- [Templates](templates/lecture-note-template.md)
- [Academic integrity note](templates/academic-integrity-note.md)

## Current Stage

当前阶段：初始化线性代数与 matrix methods 主线。建议从 18.065 Lecture 1 开始，同时用 18.06 的 subspaces、projection、least squares 和 SVD 模块做定点补课。

## Formula Style

行内公式使用 `$...$`，并在中文或英文文本两侧保留自然空格，例如矩阵 $A\in\mathbb{R}^{m\times n}$ 表示一个线性映射。块级公式优先使用独占行的 `$$`：

$$
A = U\Sigma V^T
$$

不要使用反斜杠圆括号或反斜杠方括号作为公式定界符。复杂推导不要放入 Markdown 表格；如 GitHub 对复杂公式渲染不稳定，再考虑使用 fenced `math` block。详细写法以 [lecture note template](templates/lecture-note-template.md) 为准。

## Academic Integrity

本仓库不公开完整官方作业答案，不复制学生答案，不把课程材料伪装成原创内容。习题文件只记录个人尝试、考察点、推导策略、常见错误和研究连接。
