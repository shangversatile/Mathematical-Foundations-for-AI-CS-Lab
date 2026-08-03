# Signal Processing and Graph Structure

## Scope

本文件负责 18.065 L30-L35 中的 circulant matrices、Fourier matrix、FFT、convolution、signal matrices、distance matrices、graphs and matrices。它是本仓库连接 time-series、spatiotemporal modeling 和 graph methods 的主要入口。

## Official Lecture Alignment

- 对应：18.065 Spring 2018 L30-L35。
- 18.06 回补：graph incidence matrices、Markov matrices、Fourier series、FFT。
- Stanford 补充：旧 EE263 archive 可用于 linear dynamical systems 背景；当前 EE263 已不是旧版动态系统课。

## Prerequisites

- eigenvectors and diagonalization；
- complex matrices 的基本概念；
- SVD and low-rank approximation；
- graph matrix basics；
- covariance and distance intuition。

## Relation to Other Notes

- 从 [SVD, PCA, and data compression](01-svd-pca-and-data-compression.md) 进入 signals and convolution。
- 与 [statistics, covariance, and learning](03-statistics-covariance-and-learning.md) 共享 signal/data matrix 视角。
- 为 dynamic systems、time-series 和 spatiotemporal modeling 的项目扩展预留接口。

## Core Questions to Fill Gradually

1. 为什么 circulant matrix 的 eigenvectors 与 Fourier basis 相关？
2. convolution 如何被 matrix multiplication 或 frequency-domain multiplication 表示？
3. distance matrix 与 Gram/covariance-like matrix 的关系是什么？
4. graph Laplacian、incidence matrix 和 adjacency matrix 分别编码什么结构？
5. time-series window matrix 的 SVD 与 Fourier/spectral analysis 有什么互补关系？
6. spatiotemporal data 中的 graph structure 与 temporal structure 如何分开建模？

## Research Connection

graph 和 signal processing 方法可以描述传播、平滑、频率和连接结构。但 graph smoothness 或 spectral concentration 只是结构假设，不应自动解释为因果机制。
