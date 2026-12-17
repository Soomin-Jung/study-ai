# 정규화 (Normalization)

[수학 목차](../README.md) · [확률과 손실](../07-softmax-cross-entropy.md)

<br>

## 읽는 순서

1. [통계량과 미분](01-statistics-and-gradients.md)

<br>

## 무엇을 맞추려는가

입력값의 범위가 층을 지나며 크게 변하면 다음 연산의 수치 범위와 gradient가 달라질 수 있다. 정규화는 특정 통계량을 기준으로 입력을 변환한다. 확률의 합을 1로 만드는 정규화, 벡터의 길이를 1로 만드는 정규화, 특징의 평균과 scale을 조절하는 정규화는 목적과 식이 다르다.

| 방법 | 기준 | 사용 예 |
|---|---|---|
| L2 normalization (L2 노름 정규화) | 벡터 길이 | cosine 검색 |
| Batch Normalization (배치 정규화, BN) | 배치 및 필요한 공간 축 | CNN |
| Layer Normalization (층 정규화, LN) | 개별 입력의 지정된 feature 축 | Transformer |
| Root Mean Square Normalization (제곱평균제곱근 정규화, RMSNorm) | 평균 제곱의 제곱근 | Transformer |
| Group Normalization (그룹 정규화, GN) | 입력의 채널 그룹 | Vision |

<br>

## 평균을 빼고 표준편차로 나누는 이유

평균 μ=Σx_i/n을 빼면 출력의 평균이 0이다. 분산 v=Σ(x_i-μ)²/n은 평균 주변의 제곱 편차다. 제곱근 √v는 입력과 단위가 같으므로 편차를 그 값으로 나누면 단위 없는 수가 된다.

~~~math
\hat x_i=\frac{x_i-\mu}{\sqrt{v+\epsilon}}
~~~

ε(엡실론)는 0에 가까운 분모를 피하기 위한 양의 상수다. 정규화 직후 평균은 0이고 분산은 v/(v+ε)이므로 v가 ε보다 충분히 클 때 1에 가깝다. v=0이라면 출력은 0이다. 학습 가능한 γ, β로 y_i=γ_i x̂_i+β_i를 만들어 필요한 scale과 위치를 다시 학습한다.

예: [1,2,3]의 μ=2, v=2/3. ε를 무시하면 [-1.225,0,1.225]. [11,12,13]도 중심화 결과가 같아 공통 이동에 관한 정보를 잃는다.

<br>

## LayerNorm과 BatchNorm의 축

~~~mermaid
flowchart TD
 X["Tensor: batch × token × feature"] --> A["LN: each token across features"]
 X --> B["BN: statistics across selected batch / spatial axes"]
 X --> C["RMSNorm: each token across features, no centering"]
~~~

LayerNorm은 일반적인 Transformer에서 token마다 hidden feature 통계를 계산한다. BatchNorm은 배치 등의 축에 걸쳐 통계를 계산하므로 훈련과 추론에서 통계 처리 방식이 다를 수 있다. GroupNorm은 채널 그룹별로 계산한다. 정확한 축은 해당 layer 설정을 본다.

<br>

통계를 계산하는 축이 달라지면 한 입력이 다른 출력에 미치는 범위도 달라진다. [정규화의 미분](01-statistics-and-gradients.md)에서 한 묶음의 모든 성분을 함께 이동했을 때 어느 방향의 변화가 사라지는지 계산한다.

<br>

## RMSNorm은 왜 평균을 빼지 않는가

~~~math
r=\sqrt{\frac1n\sum_i x_i^2+\epsilon},\quad y_i=\gamma_i\frac{x_i}{r}
~~~

제곱의 평균 $\frac1n\sum_i x_i^2$은 분산과 평균의 제곱 $\mu^2$을 더한 값이다. RMSNorm은 입력 중심화를 생략하고 RMS로 scale을 조절한다. 입력이 영벡터가 아니고 ε를 무시하면 양의 c에 대해 (cx)/RMS(cx)=x/RMS(x)이며, 공통 덧셈에는 불변이 아니다. [1,2,3]의 RMS=√(14/3)≈2.160, 출력≈[0.463,0.926,1.389]. 방향은 γ 적용 전 유지되지만 중심은 0이 아니다. 평균 제거를 생략해도 모델이 학습될 수 있다는 경험적 가설과 계산 단순화가 배경이다. 언제나 LN보다 우월하다는 의미는 아니다.

원전: [Batch Normalization (2015)](https://proceedings.mlr.press/v37/ioffe15.html), [Layer Normalization (2016)](https://arxiv.org/abs/1607.06450), [RMSNorm (2019)](https://arxiv.org/abs/1910.07467), [Group Normalization (2018)](https://arxiv.org/abs/1803.08494). [활성화](../activations/README.md) · [최적화](../optimization/README.md).

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 통계량과 미분](01-statistics-and-gradients.md)
<!-- lesson-nav:end -->
