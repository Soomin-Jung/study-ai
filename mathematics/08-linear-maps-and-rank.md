# 선형변환, 차원, rank와 정보 압축

[수학 목차](README.md) · [벡터·행렬](03-linear-algebra.md) · [GEMM에서 QKV까지](../llm/attention/00a-matrix-gemm-to-qkv-from-zero.md)

선형변환 A는 A(x+y)=Ax+Ay, A(cx)=cAx를 만족한다. basis vector를 어디로 보내는지 알면 모든 vector의 변환이 결정된다. 표준 좌표로 적은 행렬의 각 열은 입력 표준기저 벡터의 변환 결과다. affine의 bias는 원점을 이동하므로 엄밀한 선형변환과 구분한다.

<br>

## 내적과 projection

a·b=||a||||b||cosθ. 내적은 한 방향에 얼마나 성분이 있는지 나타낸다. 단위 벡터 u에 대한 a의 projection은 (a·u)u다. 이는 a-tu의 squared error를 최소화하여 유도할 수 있다.

~~~math
\|a-tu\|^2=\|a\|^2-2t(a^Tu)+t^2,\quad
\frac{d}{dt}\|a-tu\|^2=-2a^Tu+2t
~~~

미분이 0일 때 t=aᵀu. 두 번째 미분은 2>0이므로 최소점이다. projection은 정보의 일부 방향을 보존하고 직교 성분을 버린다.

<br>

## Rank와 정보 손실

A가 [[1,2],[2,4]]이면 두 행/열이 독립적이지 않아 rank=1이다. 서로 다른 입력 (2,0)과 (0,1)이 같은 출력 (2,4)로 간다. null space의 방향 (-2,1)은 0으로 사라진다. rank 부족은 역변환이 유일하지 않을 수 있음을 뜻한다.

~~~math
A=U\Sigma V^T
~~~

SVD는 Vᵀ로 입력의 직교 좌표를 구하고, singular values로 각 방향을 확대/축소하고, U로 출력 방향을 구성한다. rank r 근사 A_r은 큰 singular value r개만 남긴다. Frobenius norm 및 spectral norm에서 최적 rank-r 근사의 성질은 Eckart–Young–Mirsky theorem으로 정당화된다. 신경망의 task loss가 Frobenius error와 같은 것은 아니다.

<br>

## LoRA

W∈R^(d_out×d_in)에 직접 update를 학습하면 d_out×d_in개의 parameter가 필요하다. update가 저랭크 구조로 표현될 수 있다는 가설 아래 ΔW=BA, B∈R^(d_out×r), A∈R^(r×d_in)로 분해하면 r(d_in+d_out)개의 parameter를 학습한다. 실제 LoRA는 scale을 적용하고 base W를 고정한다.

예: 4096×4096, r=16. 전체 16,777,216개, adapter 131,072개로 128배 차이다. adapter 병합은 W'=W+scale·BA이며 원본 W 자체를 rank-r로 바꾸는 것이 아니다. dtype/quantization과 저장 형식에 따라 merge 비용·오차가 달라진다.

원전: [LoRA, Hu et al.](https://arxiv.org/abs/2106.09685). 연결: [MLA](../llm/attention/02-mla-low-rank-attention.md), [Pooling](../pooling/01-representation-pooling.md), [TP](../deployment/parallelism-and-kv.md).

<br>

## 랭크의 범위와 파라미터 회계

m×n 행렬의 rank는 최대 min(m,n)이다. rank(BA)≤min(rank(B),rank(A))≤r이므로 LoRA update의 rank는 r 이하이지만 합 W+BA의 rank가 r 이하가 되는 것은 아니다. 저랭크의 자유도와 실제 저장 parameter 수도 구분한다. 가령 $r=1$에서 $B$를 2배로 늘리고 $A$를 절반으로 줄이면 두 배열은 달라져도 $BA$는 같다. 일반적으로 가역인 $r\times r$ 행렬 $S$에 대해 $(BS)(S^{-1}A)=BA$이다. 같은 변화량을 표현하는 인수 쌍이 여러 개여서 저장 숫자 수만으로 독립적인 변화 방향의 수를 알 수 없다. SVD에서 U,V의 직교변환에는 반사도 포함될 수 있다. [SVD 유도와 PCA](linear-algebra/05-svd-and-pca.md).

<br>

<!-- lesson-nav:start -->
[이전: Softmax와 교차 엔트로피](07-softmax-cross-entropy.md) · [수학 목차](README.md)
<!-- lesson-nav:end -->
