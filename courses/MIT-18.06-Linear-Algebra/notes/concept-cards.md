# MIT 18.06 Concept Cards

这个文件集中维护 18.06 的 concept cards。不要为每个概念单独创建文件；每张卡片只记录足够支持复习和跨主题连接的信息。

## Subspace

### Formal definition

向量空间中的 subset 如果对 vector addition 和 scalar multiplication 封闭，并包含 zero vector，则是 subspace。

### Dimensions and symbols

常见对象包括 column space $C(A)$、nullspace $N(A)$、row space $C(A^T)$ 和 left nullspace $N(A^T)$。

### Geometric interpretation

subspace 是穿过原点的线性可达方向集合。

### Computational role

用于判断 linear system 可解性、自由度、rank deficiency 和 projection target。

### ML / AI connection

表示矩阵的 principal subspace 可作为 representation geometry 的线性摘要。

### Common confusion

subset 不一定是 subspace；必须检查封闭性。

### Related concepts

span、basis、dimension、rank、projection、SVD。

### Self-check question

为什么 affine set 通常不是 subspace？

## Projection

### Formal definition

projection 将向量映射到某个 subspace 中的最近点，通常以 Euclidean norm 为距离度量。

### Dimensions and symbols

若 $Q$ 的列正交归一，则 projection matrix 可写为 $P=QQ^T$。

### Geometric interpretation

projection 把向量分解为 subspace 内分量和 orthogonal residual。

### Computational role

least squares、PCA reconstruction 和 denoising 都依赖 projection。

### ML / AI connection

rank-k reconstruction error 可看作数据被 principal subspace 表示的误差。

### Common confusion

projection matrix 不一定 invertible；它通常会压掉 orthogonal complement。

### Related concepts

orthogonality、least squares、QR、SVD。

### Self-check question

为什么 least squares residual 必须 orthogonal to column space？

## Positive Definite Matrix

### Formal definition

symmetric matrix $A$ positive definite 当且仅当对所有非零向量 $\mathbf{x}$，有 $\mathbf{x}^T A\mathbf{x}>0$。

### Dimensions and symbols

通常 $A\in\mathbb{R}^{n\times n}$ 且 $A=A^T$。

### Geometric interpretation

positive definite quadratic form 给出每个非零方向上的正曲率或正能量。

### Computational role

用于优化中的 Hessian、least squares normal matrix 和 covariance-like objects。

### ML / AI connection

loss landscape 的局部二次近似和 covariance structure 都会遇到 positive semidefinite 或 positive definite matrices。

### Common confusion

positive entries 不等于 positive definite。

### Related concepts

eigenvalues、quadratic form、convexity、covariance。

### Self-check question

为什么 symmetric positive definite matrix 的 eigenvalues 都为正？
