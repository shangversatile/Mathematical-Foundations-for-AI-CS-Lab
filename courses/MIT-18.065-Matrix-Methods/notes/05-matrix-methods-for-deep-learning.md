# Matrix Methods for Deep Learning

## Scope

本文件负责 18.065 L26-L27 的 neural networks structure 与 backpropagation。重点是用 matrix composition、chain rule、Jacobian 和 gradient 语言理解 deep learning，而不是扩展成完整深度学习课程。

## Official Lecture Alignment

- 对应：18.065 Spring 2018 L26-L27。
- 前置连接：L19 matrix derivatives，L21-L25 optimization。
- 选学连接：L36 Alan Edelman and Julia Language，作为 computational supplement，不作为 deep learning 官方主题。

## Prerequisites

- matrix multiplication and composition；
- gradients and partial derivatives；
- least squares and optimization；
- SVD/PCA 对 representation geometry 的基本解释；
- basic neural network notation。

## Relation to Other Notes

- 依赖 [least squares, regularization, and optimization](02-least-squares-regularization-and-optimization.md)。
- 与 [statistics, covariance, and learning](03-statistics-covariance-and-learning.md) 共同支撑 model representation analysis。
- 直接连接 project 中的 internal representation drift 和 Procrustes alignment。

## Core Questions to Fill Gradually

1. neural network 每层如何被看作 affine map、nonlinearity 和 matrix composition？
2. backpropagation 中的 partial derivatives 与 Jacobian/vector-Jacobian product 如何对应？
3. hidden representation matrix 可以怎样用 SVD/PCA 分析？
4. layer-wise representation change 和 task mechanism change 为什么不能直接等同？
5. singular-value spectra、principal angles 和 Procrustes alignment 分别诊断什么？
6. reliable AI 场景下，representation drift 需要哪些额外验证？

## Boundary Note

本文件只记录 matrix methods 与 deep learning 的接口。architecture design、large-scale training recipes、optimizer engineering 和 benchmark tuning 不属于当前初始化范围。
