# SVD, PCA, and Low-Rank Structure

## Scope

本文件负责 SVD、pseudoinverse、image compression、low-rank approximation 和 PCA 的基础连接。18.06 中只做补课，深入学习放在 18.065。

## Official Lecture Alignment

- 主要对应：MIT 18.06 Spring 2010 OCW video lecture 29：Singular value decomposition。
- 定点补充：MIT 18.06 Spring 2010 OCW video lectures 31 and 33：Change of basis; image compression；Left and right inverses; pseudoinverse。
- 直接连接：18.065 L1-L8 的 SVD、PCA、Eckart-Young 和 matrix norms。

## Prerequisites

- four fundamental subspaces；
- orthogonality and projection；
- eigenvalues of symmetric matrices；
- positive semidefinite matrices。

## Relation to Other Notes

- 依赖 [linear equations and subspaces](01-linear-equations-and-subspaces.md) 和 [orthogonality, projection, least squares](02-orthogonality-projection-least-squares.md)。
- 是 18.065 主课程和 research project 的核心预备文件。
- 与 project 中的 principal subspace tracking、singular-value spectra 和 Procrustes alignment 直接相连。

## Core Questions to Fill Gradually

1. SVD 如何同时描述 row space、column space、nullspaces 和 scaling directions？
2. singular values 的衰减什么时候表示 low-dimensional structure？
3. rank-k approximation 的误差如何定义，Eckart-Young theorem 需要哪些条件？
4. PCA 与 SVD 的关系依赖怎样的数据中心化和 covariance 构造？
5. principal subspace drift 与 representation drift 如何区分？

## Key Formula Boundary

本仓库默认采用 real-valued SVD 记法：

$$
A = U\Sigma V^T
$$

如果后续使用 complex matrices，再显式改用 conjugate transpose 并说明来源。
