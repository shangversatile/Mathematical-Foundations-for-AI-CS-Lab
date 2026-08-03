# MIT 18.065 Matrix Methods

MIT 18.065 是本仓库当前主线课程。它把 linear algebra 推向 data analysis、signal processing 和 machine learning 中的 matrix methods。本仓库按照研究目标重新组织学习主题，但不改变 MIT OCW 的官方事实。

## Course Role

- 学习比例：70%-80%。
- 官方先修：18.06 Linear Algebra。
- 官方课程组成：视频、阅读材料、讲次对应习题和 final project。
- 本仓库输出：主题笔记、集中 concept card、精选习题记录、研究项目连接。

## Official Resources

- MIT 18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning, Spring 2018: https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/
- Syllabus: https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/pages/syllabus/
- Video lectures: https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/video_galleries/video-lectures/

## Stanford Supplements

以下资料只作为补充，不替代 MIT 18.065 主线：

- Stanford EE263 current site: https://ee263.stanford.edu/
- Stanford EE263 archive: https://ee263.stanford.edu/archive/
- Stanford SEE EE364A Convex Optimization I: https://see.stanford.edu/Course/EE364A

核验说明：Stanford 当前 EE263 自 Fall 2025 起不再是旧版 Introduction to Linear Dynamical Systems，而是 Matrix Methods: Singular Value Decomposition。旧版 dynamical systems 材料保留在 EE263 archive；新的 linear dynamical systems 课程编号是 EE363。仓库中涉及 Stanford dynamic systems 时必须准确说明这个变化，不能继续把当前 EE263 写成旧版动态系统课。

## Six-Week First Phase

| Week | Main 18.065 Focus | 18.06 Remediation |
| --- | --- | --- |
| 1 | L1-L3 matrix foundations and data matrices | column space, nullspace, rank |
| 2 | L4-L8 orthogonality, SVD, PCA, low-rank | projection, QR, symmetric matrices |
| 3 | L9-L13 least squares and numerical methods | conditioning, normal equations |
| 4 | L14-L20 perturbation, derivatives, statistics | covariance and positive definiteness |
| 5 | L21-L25 optimization and gradient methods | quadratic forms and curvature |
| 6 | L26-L27 neural networks; L30-L35 Fourier, signals, graphs | SVD/PCA review and graph matrices |

L28-L29 按 MIT OCW 视频页说明为未录制的 in-class lab sessions；只在需要时根据官方资源页记录为待复核材料。

## Progress

| Module | Priority | Status |
| --- | --- | --- |
| L1-L8 SVD, PCA, low-rank foundations | 一级主线 | Not started |
| L9-L13 least squares and numerical methods | 一级主线 | Not started |
| L14-L20 statistics, covariance, derivatives | 一级主线 | Not started |
| L21-L25 optimization | 一级主线 | Not started |
| L26-L27 neural networks and backpropagation | 一级主线 | Not started |
| L30-L35 Fourier, convolution, distance matrices, graphs | 一级主线 | Not started |
| L18, L20, L24, L36 | 二级或选学 | Not started |
| L28-L29 | 官方无公开视频计算环节 | Not started |

## Files

- [Course map](notes/00-course-map.md)
- [SVD, PCA, and data compression](notes/01-svd-pca-and-data-compression.md)
- [Least squares, regularization, and optimization](notes/02-least-squares-regularization-and-optimization.md)
- [Statistics, covariance, and learning](notes/03-statistics-covariance-and-learning.md)
- [Signal processing and graph structure](notes/04-signal-processing-and-graph-structure.md)
- [Matrix methods for deep learning](notes/05-matrix-methods-for-deep-learning.md)
- [Concept cards](notes/concept-cards.md)
- [Selected problems](exercises/selected-problems.md)
