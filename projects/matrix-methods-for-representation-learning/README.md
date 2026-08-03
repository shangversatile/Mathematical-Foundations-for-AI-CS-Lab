# Matrix Methods for Representation Learning

这个项目用于把 18.06 与 18.065 的矩阵方法逐步连接到 representation learning、dynamic systems、time-series、spatiotemporal modeling 和 reliable AI。项目会随课程推进逐步发展，不在初始化阶段假装已经完成实验。

## Initial Research Question

如何使用以下工具分析真实动态数据或模型内部表示的结构及其变化？

- SVD；
- PCA；
- low-rank approximation；
- covariance；
- principal subspaces；
- singular-value spectra；
- Procrustes alignment。

核心目标是比较不同时间窗口、不同 domain、不同模型 checkpoint 或不同扰动条件下的表示结构。

## Phase 1 Experiments

1. 构造时间窗口数据矩阵。
2. 计算 SVD。
3. 检查奇异值衰减。
4. 进行 rank-k 重建。
5. 加入噪声、缺失或分布变化。
6. 比较重建误差与主子空间变化。
7. 区分 data drift、representation drift 和 mechanism change。

## Key Objects

对于一个时间窗口中的表示矩阵 $X_t$，先明确 rows 和 columns 分别代表 samples、time steps、features 还是 hidden units。

基本分解为：

$$
X_t = U_t\Sigma_t V_t^T
$$

比较不同窗口时，可以先比较 singular-value spectra，再比较 principal subspaces，最后再考虑 alignment。

## Interpretation Boundary

“表示变化”不能直接推出“机制变化”。

representation drift 可能来自采样变化、噪声、缩放、旋转、domain shift、训练随机性或模型内部坐标变化。mechanism change 需要更强证据，例如可检验的动态假设、干预、结构方程、稳定预测关系或跨环境不变量。

## First Deliverables

- 一个小型 synthetic dynamic dataset；
- 一个 SVD/PCA analysis notebook 或脚本；
- singular-value spectra 的比较；
- rank-k reconstruction error 曲线；
- principal subspace angle 或 Procrustes alignment 的初步比较；
- 对 data drift、representation drift、mechanism change 的边界说明。

## Course Connections

- 18.06: subspaces、projection、least squares、eigenvalues、SVD。
- 18.065: SVD/PCA、least squares、statistics/covariance、optimization、signals、graphs、neural network representations。
- Stanford supplement: old EE263 archive 可用于 linear dynamical systems 背景；current EE263 是 Matrix Methods: Singular Value Decomposition，新的 dynamic systems 课程编号是 EE363。

## Notes

未收敛推导、实验想法、局限和后续问题记录在 [notes.md](notes.md)。
