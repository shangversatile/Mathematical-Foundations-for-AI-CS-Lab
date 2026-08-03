# Linear Equations and Subspaces

## Scope

本文件负责 18.06 中 linear equations、column space、nullspace、rank、basis、dimension 和 four fundamental subspaces 的补课。它不记录完整消元细节，除非这些细节直接影响 subspace interpretation。

## Official Lecture Alignment

- 主要对应：MIT 18.06 Spring 2010 OCW video lectures 6-10：Column space and nullspace；Solving Ax = 0；Solving Ax = b；Independence, basis, and dimension；The four fundamental subspaces。
- 定点补充：MIT 18.06 Spring 2010 OCW video lecture 11：Matrix spaces; rank 1; small world graphs。
- MIT 18.06SC Fall 2011 Unit I 中同名或相近 sessions 可作为练习和复核入口。

## Prerequisites

- vector addition 和 scalar multiplication；
- matrix-vector product；
- Gaussian elimination 的基本流程；
- linear independence 的直观含义。

## Relation to Other Notes

- 为 [projection and least squares](02-orthogonality-projection-least-squares.md) 提供 column space 与 nullspace 基础。
- 为 [SVD and low-rank structure](04-svd-pca-and-low-rank-structure.md) 提供 rank、row space 和 nullspace 语言。
- 与 18.065 的 L1-L8 matrix foundations 和 SVD/PCA 主线直接相连。

## Core Questions to Fill Gradually

1. $A\mathbf{x}=\mathbf{b}$ 的可解性为什么等价于 $\mathbf{b}$ 是否属于 column space？
2. nullspace 中的自由方向如何表示 underdetermined solution 与 non-identifiability？
3. rank、basis、dimension 在数据矩阵中分别对应什么结构信息？
4. four fundamental subspaces 如何帮助解释 least squares、pseudoinverse 和 SVD？
5. rank-one matrices 为什么是理解 low-rank representation 的最小构件？

## Research Connection

在 representation learning 中，数据矩阵或表示矩阵的 column space 可以看成 observed variation 的线性包络；nullspace 暗示不可观测或被模型压掉的方向。这个解释只是线性近似，不能直接推出真实机制。
