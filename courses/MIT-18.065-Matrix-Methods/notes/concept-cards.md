# MIT 18.065 Concept Cards

这个文件集中维护 18.065 的 concept cards。每张卡片强调 formal definition、dimensions、geometric interpretation、computational role 和 research connection。

## Singular Value Decomposition

### Formal definition

对矩阵 $A\in\mathbb{R}^{m\times n}$，SVD 写作：

$$
A = U\Sigma V^T
$$

其中 $U$ 和 $V$ 的列为 orthonormal singular vectors，$\Sigma$ 包含 nonnegative singular values。

### Dimensions and symbols

full SVD 与 thin SVD 的维度需要在具体笔记中单独写明，避免混淆。

### Geometric interpretation

SVD 把线性映射分解为 right singular directions、axis scaling 和 left singular directions。

### Computational role

用于 low-rank approximation、pseudoinverse、PCA、denoising、compression 和 subspace tracking。

### ML / AI connection

hidden representation matrix 的 singular-value spectrum 可作为表示维度和 drift 的诊断工具。

### Common confusion

singular vectors 的符号和旋转在 repeated singular values 情况下不唯一。

### Related concepts

PCA、Eckart-Young、principal subspace、pseudoinverse、condition number。

### Self-check question

为什么 SVD 比 eigen-decomposition 更适合 rectangular data matrix？

## Principal Subspace

### Formal definition

principal subspace 是由 top singular vectors 或 top eigenvectors 张成的低维子空间，具体取决于使用 data matrix 还是 covariance matrix。

### Dimensions and symbols

常见记法为 $\operatorname{span}(V_k)$ 或 $\operatorname{span}(U_k)$，必须说明 rows/columns 表示的是 samples 还是 features。

### Geometric interpretation

它表示数据变动最大的低维方向集合，而不是单个坐标轴。

### Computational role

用于 reconstruction、compression、visualization、drift detection 和 dimensionality reduction。

### ML / AI connection

可用于比较不同时间窗口、不同模型 checkpoint 或不同 domain 下的 representation geometry。

### Common confusion

principal subspace 变化不等于 mechanism change；它可能来自噪声、采样、scale、rotation 或 distribution shift。

### Related concepts

PCA、subspace angle、Procrustes alignment、covariance、low-rank approximation。

### Self-check question

如果 singular values 接近重合，principal subspace 的稳定性会怎样变化？

## Covariance Matrix

### Formal definition

中心化数据矩阵 $X$ 的 sample covariance 常写为与 $X^T X$ 成比例的矩阵，具体归一化因子取决于约定。

### Dimensions and symbols

必须先说明 $X$ 的 rows 是 samples 还是 features，再写 covariance 的维度。

### Geometric interpretation

covariance 描述变量之间共同变化的方向和强度。

### Computational role

用于 PCA、whitening、uncertainty estimation 和 distribution shift diagnostics。

### ML / AI connection

representation covariance 可用于比较模型内部表示的结构变化。

### Common confusion

covariance shift 只是统计结构变化，不自动证明 causal mechanism 改变。

### Related concepts

mean、variance、PCA、positive semidefinite matrix、singular values。

### Self-check question

为什么 covariance matrix 至少是 positive semidefinite？
