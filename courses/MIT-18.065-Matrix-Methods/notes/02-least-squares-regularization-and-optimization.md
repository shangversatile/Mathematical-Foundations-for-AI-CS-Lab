# Least Squares, Regularization, and Optimization

## Scope

本文件负责 18.065 中 least squares、four fundamental subspaces、Rayleigh quotient、positive definite matrices、multivariable calculus、iterative methods，以及它们通向 optimization 的连接。regularization 在本仓库中作为研究连接与补充推断处理，不伪装成官方主讲范围。

## Official Lecture Alignment

- 主要对应：18.065 Spring 2018 L9-L13。
- optimization 连接：L21-L25。
- 18.06 回补：projection、least squares、QR、positive definite matrices。

## Prerequisites

- projection and orthogonality；
- normal equations；
- symmetric positive definite matrices；
- gradients of scalar functions；
- conditioning 的基本直觉。

## Relation to Other Notes

- 依赖 [SVD, PCA, and data compression](01-svd-pca-and-data-compression.md) 中的 subspace geometry。
- 为 [matrix methods for deep learning](05-matrix-methods-for-deep-learning.md) 提供 gradient 和 optimization 基础。
- 与 research project 中的 reconstruction error、rank-k approximation 和 noisy/missing data experiments 直接相连。

## Core Questions to Fill Gradually

1. least squares 的 residual condition 如何从 projection 得到？
2. Rayleigh quotient 为什么把 matrix spectrum 和 optimization 连接起来？
3. positive definite matrix 如何决定局部二次目标的 curvature？
4. iterative methods 和 preconditioners 在什么情况下比直接求解更重要？
5. regularization 如何改变解的稳定性和 bias-variance tradeoff？
6. optimization 误差、approximation 误差和 data noise 如何区分？

## Boundary Note

regularization、ridge regression、Tikhonov interpretation 等内容如果来自课堂以外，需要标记为 Mathematical foundation 或 Research connection，不能写成 18.065 官方讲次事实。
