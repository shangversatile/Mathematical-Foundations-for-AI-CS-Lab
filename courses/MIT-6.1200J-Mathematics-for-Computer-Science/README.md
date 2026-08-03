# MIT 6.1200J Mathematics for Computer Science

本目录是仓库中的 proof and discrete mathematics 支持轨道。它已经统一迁移到 `courses/` 下，与 MIT 18.06、MIT 18.065 和 Probability Upgrade Track 保持同一层级。

MIT 6.1200J 不是当前矩阵方法主线；它是可继续更新的基础支持内容，继续支撑 proof maturity、formal modeling、induction、invariants、graphs、counting 和 discrete probability。当前主线仍是 MIT 18.065，MIT 18.06 用于 linear algebra 定点补课。

## Course Role

| Track | Role in this repository |
| --- | --- |
| MIT 18.065 Matrix Methods | 当前主课程，连接 matrix methods、data analysis、signal processing 和 machine learning |
| MIT 18.06 Linear Algebra | 当前定点补课课程，补齐 subspaces、projection、least squares、SVD 等基础 |
| MIT 6.1200J Mathematics for Computer Science | 支持性 proof/discrete mathematics 轨道，用来训练严密陈述、证明结构和离散建模 |
| Probability Upgrade Track | 后续 probability、uncertainty 和 reliable AI 强化轨道 |

6.1200J 的价值不是替代线性代数主线，而是让后续研究笔记中的 claim、assumption、definition、counterexample 和 guarantee 更可靠。

## Official Resources

- MIT 6.1200J Mathematics for Computer Science, Spring 2024: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/
- Official readings page: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/
- Current working entry: Lecture 1 - Predicates, Sets, and Proofs: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/resources/lecture-1-predicates-sets-and-proofs/

具体讲次、readings 和 problem set 结构以 MIT OCW 官方页面为准。本仓库中的总结、问题和研究连接是个人学习产物，不应写成 MIT 官方材料。

## Learning Scope

重点保留以下能力训练：

- propositions、predicates、sets、quantifiers；
- proof vs example vs computation；
- direct proof、contrapositive、contradiction、case analysis；
- induction、strong induction、invariants；
- recurrences、asymptotic reasoning、state machines；
- graph theory、connectivity、paths、cycles、degree arguments；
- counting、finite sample spaces、discrete probability；
- counterexample search and assumption auditing。

低优先级内容不会被删除，但只有在它支持当前 matrix methods、graph methods、reliable AI 或 representation/mechanism learning 时才继续展开。

## Directory Map

| Path | Purpose | Status |
| --- | --- | --- |
| [00-course-positioning/](00-course-positioning/course-positioning.md) | 记录 6.1200J 对 CS/AI 研究训练的定位 | Support note |
| [01-lecture-notes/lecture-01-guided-study.md](01-lecture-notes/lecture-01-guided-study.md) | Lecture 1 guided study scaffold，包含学习前后问题 | Working scaffold |
| [01-lecture-notes/lecture-01-active-learning.md](01-lecture-notes/lecture-01-active-learning.md) | Lecture 1 working note，包含已重建内容和后续交互修正 | Active working note |
| [02-proof-patterns/](02-proof-patterns/proof-patterns-overview.md) | proof patterns、induction 和 invariant reasoning | Support material |
| [03-math-derivations/](03-math-derivations/derivation-template.md) | proof/derivation 记录格式 | Course-local template |
| [04-problem-set-reflections/](04-problem-set-reflections/ps-reflection-template.md) | problem set reflection，不发布完整官方答案 | Course-local template |
| [05-coding-experiments/](05-coding-experiments/README.md) | 小型代码实验，用于检查逻辑结构和边界案例 | Has first experiment |
| [06-concept-maps/](06-concept-maps/concept-map-template.md) | concept map 模板，用于组织离散概念依赖 | Course-local template |
| [07-reflection-log/](07-reflection-log/week-01.md) | 学习反思、误区和交互后修正 | Active reflection log |

## Current Content State

已经保留的真实内容包括 Lecture 1 guided study、Lecture 1 working note、proof pattern overview、induction/invariant note、truth-table experiment 和 week 01 reflection。

现有 `TODO` 主要是 guided study 中留给学习者回答的问题，不是为了填充目录的空文件。后续更新时，应优先把这些问题转化为个人答案、错误修正和可复用 proof patterns，而不是继续创建新空文件。

## Update Workflow

1. 先读官方 lecture 或 readings。
2. 在 guided study 中回答关键问题。
3. 把已经理解的内容整合进 working note。
4. 将可复用证明方法沉淀到 proof patterns。
5. 必要时添加一个小型 coding experiment，但明确它只用于检查有限结构，不替代证明。
6. 在 reflection log 中记录误区、修正和与 AI/CS 研究的连接。

## Relationship to Research Direction

长期研究方向是 `Representation and Mechanism Learning in Real-World Dynamic Systems`。6.1200J 对这个方向的贡献主要是方法论层面的：

- 用 predicates 和 quantifiers 精确定义评价对象和失败条件；
- 用 induction 和 invariants 分析递归、迭代和状态转移过程；
- 用 graph concepts 支撑 dependency structure、causal graphs 和 message passing；
- 用 counting and probability 为 uncertainty、evaluation 和 reliability 建立离散基础；
- 用 counterexamples 防止把 empirical success 误写成 universal guarantee。

## Public Notes Boundary

本目录不公开完整 MIT 官方作业答案，不复制学生答案。problem set 相关文件只记录个人尝试、错误类型、证明策略、抽象模式和后续复习点。

## Formula and Markdown Style

公式规则与仓库根 README 保持一致：简单行内公式使用 `$...$`，块级公式使用独占行的 `$$ ... $$`。复杂公式如果在 GitHub 上渲染不稳定，可以改用 fenced `math` block；不要使用反斜杠圆括号或反斜杠方括号。
