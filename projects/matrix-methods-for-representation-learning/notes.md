# Project Notes

这个文件记录 matrix methods for representation learning 项目中尚未收敛的推导、实验想法、局限和后续问题。它不是 polished report。

## Open Derivations

- rank-k reconstruction error 如何随 noise level、missingness 和 distribution shift 变化？
- principal subspace angle 与 Procrustes alignment 分别对 rotation、scale 和 subspace change 有多敏感？
- covariance shift 和 singular-value spectrum shift 在什么条件下给出相同或不同诊断？

## Experiment Ideas

- synthetic low-rank dynamic system：生成低秩信号并逐步改变噪声、rank 或 transition structure。
- sliding-window SVD：对时间窗口矩阵 $X_t$ 计算 singular-value spectra。
- missing data stress test：随机缺失与结构化缺失分别如何影响 reconstruction error？
- representation checkpoint comparison：比较模型训练早期、中期、后期 hidden representations 的 principal subspaces。

## Interpretation Risks

- 表示坐标可能发生旋转，但任务相关结构不一定改变。
- singular values 变化可能来自 scaling，而不是新机制。
- principal subspace drift 可能来自采样差异或有限样本噪声。
- low reconstruction error 不代表模型学到了真实机制。

## Questions to Revisit

1. 哪些 drift metrics 对 orthogonal transformations 不敏感？
2. 如何把 graph structure 加入 time-window representation matrix？
3. dynamic systems 中的 stable modes 与 representation principal components 是否可以建立可检验连接？
4. reliable AI 场景下，什么证据足以支持 mechanism change 的弱结论？
