# SVD, PCA, and Data Compression

## Scope

本文件负责 18.065 L1-L8 的 matrix foundations、SVD、PCA、low-rank approximation、matrix norms 和 data compression。它是当前主线的起点。

## Official Lecture Alignment

- 对应：18.065 Spring 2018 L1-L8。
- 前置补课：18.06 的 subspaces、orthogonality、projection、symmetric matrices。
- 后续连接：statistics/covariance、representation learning project、signal processing and graphs。

## Prerequisites

- column space、row space、nullspace；
- orthogonal vectors and orthogonal matrices；
- eigenvalues of symmetric matrices；
- basic least squares。

## Relation to Other Notes

- 与 18.06 的 [SVD and low-rank structure](../../MIT-18.06-Linear-Algebra/notes/04-svd-pca-and-low-rank-structure.md) 互相补充。
- 为 [statistics, covariance, and learning](03-statistics-covariance-and-learning.md) 提供 PCA 入口。
- 直接服务于 [matrix methods for representation learning](../../../projects/matrix-methods-for-representation-learning/README.md)。

## Core Questions to Fill Gradually

1. data matrix 的 rows 和 columns 在不同任务中分别代表什么对象？
2. SVD 中 $U$、$\Sigma$、$V$ 的几何和计算意义是什么？
3. singular-value spectra 如何揭示低秩结构、噪声或近似维度？
4. Eckart-Young theorem 的 rank-k 最优性在哪种 norm 下成立？
5. PCA 与 SVD 的关系如何依赖 centering、scaling 和 covariance 构造？
6. data compression 与 representation learning 的目标有什么相同和不同？

## Working Formula

本主题的核心分解是：

$$
A = U\Sigma V^T
$$

后续需要补充 rank-k approximation：

$$
A_k = U_k\Sigma_k V_k^T
$$
