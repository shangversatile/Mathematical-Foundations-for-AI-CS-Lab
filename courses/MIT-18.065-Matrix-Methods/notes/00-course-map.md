# MIT 18.065 Course Map

这个文件把 MIT 18.065 Spring 2018 的官方讲次映射到本仓库的研究型学习结构。第一层是 MIT OCW 官方讲题，第二层是仓库主题组织，第三层才是研究连接。研究连接不等于官方讲次内容。

## Priority Labels

- 一级主线：当前主课程必须推进。
- 二级或选学：按研究需要回看。
- 待核验：只记录已经官方页面显示但尚未深入整理的内容。

## Official MIT Structure to Repository Topics

| Course version | Official lecture or unit | Official topic | Repository topic | Priority |
| --- | --- | --- | --- | --- |
| MIT 18.065 Spring 2018 | Lectures 1-8 | Column space; multiplying and factoring matrices; orthonormal columns; eigenvalues and eigenvectors; positive definite and semidefinite matrices; SVD; Eckart-Young; norms | SVD, PCA, and data compression | 一级主线 |
| MIT 18.065 Spring 2018 | Lectures 9-13 | Four ways to solve least squares problems; difficulties with Ax = b; minimizing the norm of x subject to Ax = b; computing eigenvalues and singular values; randomized matrix multiplication | Least squares and numerical methods | 一级主线 |
| MIT 18.065 Spring 2018 | Lectures 14-17, 19 | Low rank changes in A and its inverse; matrices depending on a parameter t; derivatives of inverse and singular values; rapidly decreasing singular values; saddle points and maxmin principle | Perturbation, derivatives, statistics-facing matrix methods | 一级主线 |
| MIT 18.065 Spring 2018 | Lectures 18, 20 | Counting parameters in SVD, LU, QR, saddle points; definitions and inequalities | Parameter counting, inequalities, probability/statistics review | 二级或选学 |
| MIT 18.065 Spring 2018 | Lectures 21-23, 25 | Minimizing a function step by step; gradient descent; accelerating gradient descent; stochastic gradient descent | Optimization | 一级主线 |
| MIT 18.065 Spring 2018 | Lecture 24 | Linear programming and two-person games | Optimization extension | 二级或选学 |
| MIT 18.065 Spring 2018 | Lectures 26-27 | Structure of neural nets for deep learning; backpropagation and partial derivatives | Matrix methods for deep learning | 一级主线 |
| MIT 18.065 Spring 2018 | Lectures 28-29 | In-class lab sessions; videos not available because they were not recorded | Lab sessions | 待核验 |
| MIT 18.065 Spring 2018 | Lectures 30-35 | Completing a rank-one matrix and circulants; Fourier matrix; CNN convolution rule; neural nets and the learning function; distance matrices and Procrustes problem; finding clusters in graphs | Signal processing and graph structure | 一级主线 |
| MIT 18.065 Spring 2018 | Lecture 36 | Alan Edelman and Julia Language | Julia / computational supplement | 二级或选学 |

## Research Connections and Boundaries

- PCA 在本仓库中主要作为 SVD、covariance 和 low-rank approximation 的研究连接；如果某讲没有直接讲 PCA，不把 PCA 写成该讲的官方主题。
- regularization、ridge、Tikhonov 等内容若来自 18.065 课堂以外，标记为 Mathematical foundation 或 Research connection，不写成官方讲题。
- CKA、CCA、representation drift、mechanism change 等不属于 18.065 Spring 2018 的官方讲题；它们只作为后续 representation learning research connections。
- L28-L29 只按 MIT OCW 视频页说明为未录制的 in-class lab sessions；不编造课堂计算细节。
- L36 官方讲题是 Alan Edelman and Julia Language，不是分类模型案例。

## Thematic Organization

### 1. L1-L8: Matrix Foundations, SVD, PCA, Low-Rank

学习目标：建立 data matrix 的行、列、rank 和 subspace 视角；用 SVD 解释 principal directions 与 singular-value spectra；把 low-rank approximation 与 PCA/data compression 建立连接。

### 2. L9-L13: Least Squares and Numerical Methods

学习目标：把 least squares、minimum norm solution、eigenvalue/singular-value computation 与 numerical stability 连接起来。

### 3. L14-L20: Perturbation, Matrix Derivatives, Statistics

学习目标：理解 low-rank updates、matrix derivatives、singular value behavior、parameter counting 和 inequalities。统计解释只作为后续 covariance/learning 连接逐步补充。

### 4. L21-L25: Optimization

学习目标：把 stepwise minimization、gradient descent、momentum 和 SGD 连接到 matrix conditioning 与 learning algorithms。

### 5. L26-L27: Neural Networks and Backpropagation

学习目标：用 matrix composition、partial derivatives 和 chain rule 理解 neural networks 与 backpropagation。

### 6. L30-L35: Circulant, Fourier, Convolution, Distance Matrices, Graphs

学习目标：理解 circulant/Fourier/convolution/distance/graph matrices 如何为 signal processing、spatiotemporal modeling 和 graph methods 提供矩阵语言。
