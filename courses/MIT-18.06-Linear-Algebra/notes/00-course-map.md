# MIT 18.06 Course Map

这个文件把 MIT 18.06 官方资源重新组织为本仓库的补课地图。表中的 lecture 编号只指 MIT 18.06 Spring 2010 OCW video lectures；18.06SC Fall 2011 使用 unit/session 名称，不与 Spring 2010 lecture 编号混用。

## Priority Labels

- 一级必补：进入 18.065 和研究项目前必须能解释、计算和使用。
- 二级定点补充：遇到相关主题时回看。
- 低优先级：保留索引，不作为当前主线。

## Official MIT Structure to Repository Topics

| Course version | Official lecture or unit | Official topic | Repository topic | Priority |
| --- | --- | --- | --- | --- |
| MIT 18.06 Spring 2010 OCW video lectures | Lectures 1-5 | The geometry of linear equations; elimination with matrices; multiplication and inverse matrices; factorization into A = LU; transposes, permutations, spaces R^n | Foundation diagnosis | 二级定点补充 |
| MIT 18.06SC Fall 2011 | Unit I: Ax = b and the Four Subspaces | The Geometry of Linear Equations; Elimination with Matrices; Multiplication and Inverse Matrices; Factorization into A = LU; Transposes, Permutations, Vector Spaces | Foundation diagnosis and practice | 二级定点补充 |
| MIT 18.06 Spring 2010 OCW video lectures | Lectures 6-10 | Column space and nullspace; solving Ax = 0; solving Ax = b; independence, basis, and dimension; the four fundamental subspaces | Subspaces | 一级必补 |
| MIT 18.06SC Fall 2011 | Unit I: Ax = b and the Four Subspaces | Column Space and Nullspace; Solving Ax = 0; Solving Ax = b; Independence, Basis and Dimension; The Four Fundamental Subspaces | Subspaces self-study and exercises | 一级必补 |
| MIT 18.06 Spring 2010 OCW video lectures | Lecture 11 | Matrix spaces; rank 1; small world graphs | Matrix spaces and rank-one intuition | 二级定点补充 |
| MIT 18.06 Spring 2010 OCW video lectures | Lectures 14-17 | Orthogonal vectors and subspaces; projections onto subspaces; projection matrices and least squares; orthogonal matrices and Gram-Schmidt | Projection and least squares | 一级必补 |
| MIT 18.06SC Fall 2011 | Unit II: Least Squares, Determinants and Eigenvalues | Orthogonal Vectors and Subspaces; Projections onto Subspaces; Projection Matrices and Least Squares; Orthogonal Matrices and Gram-Schmidt | Projection and least squares self-study | 一级必补 |
| MIT 18.06 Spring 2010 OCW video lectures | Lectures 18-20 | Properties of determinants; determinant formulas and cofactors; Cramer's rule, inverse matrix, and volume | Determinants | 低优先级 |
| MIT 18.06 Spring 2010 OCW video lectures | Lectures 21-25 | Eigenvalues and eigenvectors; diagonalization and powers of A; differential equations and exp(At); Markov matrices and Fourier series; symmetric matrices and positive definiteness | Spectrum and positive definiteness | 一级必补 |
| MIT 18.06SC Fall 2011 | Unit II and Unit III sessions | Eigenvalues and Eigenvectors; Diagonalization and Powers of A; Markov Matrices; Fourier Series; Symmetric Matrices and Positive Definiteness | Spectrum, Markov, Fourier, positive definiteness | 一级必补 / 二级定点补充 |
| MIT 18.06 Spring 2010 OCW video lectures | Lecture 26 | Complex matrices; fast Fourier transform | Fourier and numerical structure | 二级定点补充 |
| MIT 18.06 Spring 2010 OCW video lectures | Lectures 27-28 | Positive definite matrices and minima; similar matrices and Jordan form | Positive definiteness extensions | 二级定点补充 |
| MIT 18.06 Spring 2010 OCW video lectures | Lectures 29, 31, 33 | Singular value decomposition; change of basis and image compression; left and right inverses and pseudoinverse | SVD and low-rank structure | 一级必补 |
| MIT 18.06SC Fall 2011 | Unit III: Positive Definite Matrices and Applications | Singular Value Decomposition; Change of Basis; Image Compression; Left and Right Inverses; Pseudoinverse | SVD self-study and exercises | 一级必补 |
| MIT 18.06 Spring 2010 OCW video lectures | Lecture 12 | Graphs, networks, incidence matrices | Graph matrix foundations | 二级定点补充 |
| MIT 18.06 Spring 2010 OCW video lectures | Lecture 34 | Final course review | Review and diagnostic check | 二级定点补充 |

## Watching Guidance

- 视频主入口使用 MIT 18.06 Spring 2010 OCW video lectures。
- 练习和结构化复习使用 MIT 18.06SC Fall 2011 unit/session pages。
- 不把 18.06SC session 顺序当作 Spring 2010 lecture 编号。
- 如果某个 18.06SC session 与 Spring 2010 lecture 的对应关系不清楚，只写 unit/session 名称，不写推测编号。

## Current First Remediation Set

第一组定点补课从 MIT 18.06 Spring 2010 OCW video lectures 的 Lectures 6-10 开始：Column space and nullspace、Solving Ax = 0、Solving Ax = b、Independence, basis, and dimension、The four fundamental subspaces。配套练习使用 MIT 18.06SC Fall 2011 Unit I 中同名或相近 sessions。

## Core Questions

1. 为什么 column space 决定 Ax = b 是否可解？
2. nullspace 如何描述 non-identifiability？
3. residual 为什么必须 orthogonal to column space？
4. positive definiteness 如何连接 curvature、energy 和 optimization？
5. SVD 如何统一 four fundamental subspaces、low-rank approximation 和 pseudoinverse？
6. graph、Markov 和 Fourier 结构如何进入 time-series、spatiotemporal modeling 和 graph methods？
