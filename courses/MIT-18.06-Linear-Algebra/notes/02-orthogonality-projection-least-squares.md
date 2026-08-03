# Orthogonality, Projection, and Least Squares

## Scope

本文件负责 orthogonality、projection matrix、least squares、QR 和 Gram-Schmidt。重点不是背公式，而是理解 residual、column space、numerical stability 与 overdetermined systems 的关系。

## Official Lecture Alignment

- 主要对应：MIT 18.06 Spring 2010 OCW video lectures 14-17：Orthogonal vectors and subspaces；Projections onto subspaces；Projection matrices and least squares；Orthogonal matrices and Gram-Schmidt。
- 回看依赖：MIT 18.06 Spring 2010 OCW video lectures 6-10 的 subspace、basis、dimension 和 four fundamental subspaces。
- 后续连接：18.065 L9-L13 的 least squares、numerical methods 和 iterative methods。

## Prerequisites

- inner product 与 norm；
- column space；
- linear independence；
- matrix transpose；
- solving linear systems。

## Relation to Other Notes

- 依赖 [linear equations and subspaces](01-linear-equations-and-subspaces.md)。
- 为 18.065 的 regularization、optimization 和 gradient-based methods 提供几何基础。
- 与 [SVD and low-rank structure](04-svd-pca-and-low-rank-structure.md) 共同解释 projection onto principal subspaces。

## Core Questions to Fill Gradually

1. 为什么 least squares 的最优 residual 与 column space 正交？
2. projection matrix $P$ 满足哪些结构性质，几何上意味着什么？
3. normal equations 为什么可能放大 conditioning 问题？
4. QR 如何把 least squares 从投影问题变成更稳定的坐标问题？
5. 在动态数据窗口中，projection error 可以如何作为 representation quality 的诊断？

## Key Formula Boundary

normal equations 是本主题的核心对象：

$$
A^T A\hat{\mathbf{x}} = A^T\mathbf{b}
$$

使用时必须同时记录它的几何来源和数值风险。
