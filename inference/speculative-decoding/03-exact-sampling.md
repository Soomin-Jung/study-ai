# 추측적 디코딩은 왜 원래 확률분포를 바꾸지 않는가

[목차](README.md) · [조건부 확률](../../mathematics/06-probability-from-events.md) · [Softmax](../../mathematics/07-softmax-cross-entropy.md)

원전: Leviathan, Kalman, Matias, *Fast Inference from Transformers via Speculative Decoding* ([2022-11-30, ICML 2023](https://arxiv.org/abs/2211.17192)); Chen et al., *Accelerating Large Language Model Decoding with Speculative Sampling* ([2023-02-02](https://arxiv.org/abs/2302.01318)). 아래는 두 연구의 핵심 규칙에 대한 독립적인 수학적 유도다.

<br>

## 미래를 모르는 모델이 어떻게 여러 토큰을 검증하는가

Autoregressive Decoding(자기회귀 디코딩)은 다음 토큰이 이전 토큰에 의존한다. 그러나 후보 토큰이 이미 주어지면 causal mask(인과 마스크)를 적용한 target model(목표 모델)은 여러 위치의 조건부 분포를 한 번의 forward(순전파)에서 평가할 수 있다.

~~~mermaid
flowchart LR
 C["확정 prefix"] --> D["Draft: x1 → x2 → x3"]
 D --> T["Target: 각 위치의 분포를 함께 계산"]
 C --> T
 T --> V["앞에서부터 accept / reject"]
 V --> A["확정 prefix + 보정 토큰"]
 A --> N["다음 round"]
~~~

후보 x2는 x1을 조건으로 계산된다. x1이 거부되면 그 뒤의 분포는 잘못된 prefix를 조건으로 하므로 버린다. 모든 후보가 수락되면 일반적인 선형 speculative sampling에서는 마지막 target 분포에서 추가 토큰을 뽑을 수 있다.

<br>

## 왜 확률의 비율로 수락하는가

한 위치에서 target 분포를 p(x), draft 분포를 q(x)라 한다. 두 분포는 같은 어휘 집합 위에 있고, 온도·샘플링 제약 등을 적용한 실제 분포를 사용해야 한다.

후보 x를 q에서 뽑고 수락 확률을 a(x)라고 하면 x가 수락되어 나올 확률은 q(x)a(x)다. 이 확률이 target이 원하는 p(x)보다 커서는 안 된다. 동시에 수락 확률을 최대화하고 싶다.

~~~math
0\le a(x)\le1,\quad q(x)a(x)\le p(x)
~~~

두 조건을 만족하는 가장 큰 a(x)는 다음이다(q(x)>0인 후보).

~~~math
a(x)=\min\left(1,\frac{p(x)}{q(x)}\right)
~~~

따라서 수락으로 소비하는 확률 질량은 min(p(x),q(x))다. p가 q보다 큰 위치에서는 아직 남은 확률을 추가해야 한다. 반대로 q가 p보다 큰 위치는 수락 과정에서 이미 초과분을 제거했다.

![Target, draft 및 겹치는 확률 질량](assets/probability-overlap.svg)

<br>

## 첫 거부에서 무엇을 뽑는가

남은 target 확률 질량을 r(x)=max(p(x)-q(x),0)라고 한다. 전체 거부 확률 R은 1-Σ min(p,q)와 같으며 Σr(x)=R이다. R>0이면 보정 분포는 r(x)/R이다.

~~~math
P(\text{최종 출력}=x)
=\min(p(x),q(x))+R\frac{r(x)}{R}=p(x)
~~~

이것이 출력 분포 보존의 핵심 증명이다. R=0이면 거부가 발생하지 않아 보정 분포가 필요 없다. q(x)=0인 항은 draft 후보로 나오지 않지만 residual로 출력될 수 있다.

숫자 예: p=[0.5,0.3,0.2], q=[0.7,0.2,0.1]이면 A의 수락 확률은 5/7, B와 C는 1이다. 수락 질량 [0.5,0.2,0.1]의 합은 0.8이다. 거부 확률 0.2에서 residual [0,0.1,0.1]을 정규화한 [0,0.5,0.5]로 뽑는다. 최종 확률은 정확히 [0.5,0.3,0.2]다.

<br>

## Total Variation Distance와 acceptance의 관계

Total Variation Distance(총변동거리, TV)는 두 확률 분포의 차이를 측정한다. 각 x에서 min(p,q)=(p+q-|p-q|)/2이고 두 분포의 합은 각각 1이므로

~~~math
\mathbb E_q[a(X)]
=\sum_x\min(p(x),q(x))
=1-\frac12\sum_x|p(x)-q(x)|
=1-\mathrm{TV}(p,q)
~~~

이다. TV가 작을수록 이상적인 표준 수락 규칙의 한 위치 기대 수락률은 높다. 이 항등식은 DSpark의 confidence 학습 목표가 왜 L1 거리와 연결되는지 설명한다. KL divergence를 줄이는 학습과 TV를 직접 줄이는 학습의 목적은 관련되어 있지만 동일하지 않다.

<br>

## Lossless의 정확한 의미

Greedy decoding(탐욕적 디코딩)에서는 target이 선택한 토큰과 일치하는 prefix를 확정하는 방식이 가능하다. 확률 샘플링에서는 위와 같은 정당한 보정 절차가 필요하다. 확률분포가 동일하다는 것은 같은 random seed에서 모든 실행의 문자열이 동일하다는 뜻이 아니다. 부동소수점, 난수 소비 순서, logits processor, tree proposal의 샘플링 규칙이 달라질 수 있다.

여기서 유도한 식은 표준 선형 proposal의 정확한 확률 규칙이다. tree·block verification은 그 후보 생성과 수락 알고리즘의 정의에 맞는 별도 증명이 필요하다. 단순 confidence threshold나 top-k 일치만으로 stochastic lossless를 주장할 수 없다.

연결: [기대 수락 길이와 비용](04-acceptance-and-cost.md) · [DSpark](08-dspark.md).
