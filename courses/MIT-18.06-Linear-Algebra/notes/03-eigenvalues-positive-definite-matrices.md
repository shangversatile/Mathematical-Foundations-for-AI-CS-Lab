# Eigenvalues and Positive Definite Matrices

## Scope

本文件负责 eigenvalues、eigenvectors、diagonalization、symmetric matrices、positive definite matrices 和 quadratic forms。重点是把谱分解和 repeated dynamics、curvature、energy landscape 连接起来。

## Official Lecture Alignment

- 主要对应：MIT 18.06 Spring 2010 OCW video lectures 21-25：Eigenvalues and eigenvectors；Diagonalization and powers of A；Differential equations and exp(At)；Markov matrices and Fourier series；Symmetric matrices and positive definiteness。
- 定点补充：MIT 18.06 Spring 2010 OCW video lectures 27-28：Positive definite matrices and minima；Similar matrices and Jordan form。
- 低优先级相关：determinant 与 characteristic polynomial 的计算细节。

## Prerequisites

- matrix multiplication；
- basis and coordinates；
- linear independence；
- transpose and symmetric matrices；
- basic optimization intuition。

## Relation to Other Notes

- 与 [linear equations and subspaces](01-linear-equations-and-subspaces.md) 共享 basis 与 diagonalization 语言。
- 为 18.065 的 statistics、covariance、optimization 和 random matrix discussions 提供基础。
- 与 [SVD and low-rank structure](04-svd-pca-and-low-rank-structure.md) 形成 symmetric/eigen 与 rectangular/SVD 两条谱方法线索。

## Core Questions to Fill Gradually

1. eigenvector 为什么是 linear map 下方向不变的坐标？
2. diagonalization 如何简化 powers of matrices 和 discrete-time dynamics？
3. symmetric matrix 的 orthogonal eigenbasis 为什么对 covariance 和 PCA 重要？
4. positive definiteness 如何刻画 quadratic form 的 curvature？
5. 在 dynamic systems 中，eigenvalues 的大小和相位如何影响长期行为？

## Research Connection

谱结构常被用来描述系统的 dominant modes。但在非线性真实系统或 learned representations 中，eigenvalue-level 证据只支持局部或线性化解释，不能单独证明机制变化。
