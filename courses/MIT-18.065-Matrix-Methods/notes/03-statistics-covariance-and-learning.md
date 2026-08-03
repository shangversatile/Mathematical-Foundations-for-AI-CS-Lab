# Statistics, Covariance, and Learning

## Scope

本文件负责 18.065 L14-L20 中与 perturbation、matrix derivatives、probability、mean、variance、covariance 和 learning 相关的内容。L18 与 L20 按二级优先级处理。

## Official Lecture Alignment

- 主要对应：18.065 Spring 2018 L14-L17, L19。
- 二级或选学：L18 convergence of random matrices，L20 mean/variance/probability。
- 前置补课：18.06 symmetric matrices、positive semidefinite matrices 和 PCA。

## Prerequisites

- SVD and eigenvalues；
- orthonormal columns；
- basic probability language；
- mean and variance；
- matrix calculus basics。

## Relation to Other Notes

- 从 [SVD, PCA, and data compression](01-svd-pca-and-data-compression.md) 延伸到 covariance/PCA。
- 为 reliable AI 中的 uncertainty、distribution shift 和 representation drift 提供基础诊断语言。
- 与 project 的 singular-value spectra 和 principal subspace change 直接相连。

## Core Questions to Fill Gradually

1. covariance matrix 为什么是 symmetric positive semidefinite？
2. PCA 是在最大化 variance、最小化 reconstruction error，还是两者的等价表述？
3. sample covariance 在有限样本和 high-dimensional setting 下会有哪些不稳定性？
4. matrix derivatives 如何支持 learning algorithms 的 gradient computation？
5. random matrix convergence 的结论在本仓库中哪些需要待核验？
6. 如何区分 statistical variation、data drift 和 representation drift？

## Research Boundary

covariance 变化可以提示数据分布或表示结构变化，但不能直接证明 underlying mechanism change。机制变化需要额外的建模假设、干预证据或可检验的动态结构。
