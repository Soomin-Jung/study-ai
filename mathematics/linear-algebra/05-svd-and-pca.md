# 특잇값 분해와 주성분 분석

[수학 목차](../README.md)

<br>

## 왜 AᵀA를 보는가

직사각 행렬 A∈R^(m×n)는 고유값 분해를 직접 적용할 수 없다. 그러나 AᵀA는 n×n 대칭 행렬이다. 모든 v에서 vᵀAᵀAv=||Av||²≥0이므로 고유값은 음이 아니다. 정규직교 고유벡터 v_i와 고유값 λ_i에서 특잇값 σ_i=√λ_i를 정의한다. σ_i>0이면 u_i=Av_i/σ_i이며 서로 정규직교한다.

~~~math
A=\sum_{i=1}^{r}\sigma_i u_i v_i^T=U_r\Sigma_rV_r^T
~~~

r은 rank다. 이것이 compact Singular Value Decomposition(특잇값 분해, SVD)이다. full SVD는 나머지 직교기저와 0 특잇값을 포함한다. v_i 방향 입력을 σ_i배로 확대해 u_i 방향에 보낸다는 뜻이다. 직교변환에는 회전뿐 아니라 반사가 포함될 수 있다.

<br>

## 저랭크 근사의 오차

A=diag(4,1)이면 특잇값은 4와 1이다. rank-1 근사 diag(4,0)은 두 번째 방향을 버린다. Frobenius norm(프로베니우스 노름, 모든 원소 제곱합의 제곱근)의 오차는 1이다. 일반적으로 가장 큰 k개 특잇값을 남기면 Eckart–Young–Mirsky 정리에 의해 Frobenius 및 spectral norm의 최적 rank-k 근사를 얻는다.

![특잇값과 누적 제곱 에너지](../assets/math-review-svd.svg)

그림은 가상 특잇값 [4,2,1,0.5]의 개별 크기다. 상위 두 값의 제곱합은 20, 전체는 21.25로 약 94.1%다. task 정확도 94.1%라는 의미가 아니다.

<br>

## PCA는 무엇을 최대화하는가

N개의 중심화된 데이터가 행으로 쌓인 X∈R^(N×d)에서 표본 공분산 C=XᵀX/(N-1)(N>1)다. 단위 방향 v로 투영한 값 Xv의 표본 분산은 vᵀCv다. C의 직교 고유기저에서 v를 전개하면 이 값은 고유값의 가중평균이 된다. 가장 큰 고유값 방향을 고르면 분산이 최대다. 그다음에는 직교 조건을 추가한다. 이것이 Principal Component Analysis(주성분 분석, PCA)의 기준이다.

PCA는 분산이 큰 방향을 보존하며 반드시 분류에 중요한 방향을 보존하는 것은 아니다. LoRA는 pretrained weight에 저랭크 update를 학습하는 방법이지 PCA 또는 SVD 압축 그 자체가 아니다.

참고: [Mathematics for Machine Learning, Matrix Decompositions](https://mml-book.github.io/).

<br>

<!-- lesson-nav:start -->
[이전: 고유값](03-eigen.md) · [상위 목차](README.md) · [다음: 선형변환의 기하학적 의미](08-transformations-and-geometry.md)
<!-- lesson-nav:end -->
