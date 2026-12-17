# 확률의 구조: 사건에서 조건부 확률까지

[수학 목차](README.md) · [지수와 로그](00-functions-exponents-logarithms.md) · [Decision](../decision/README.md)

<br>

## 사건과 분포

표본공간 Ω는 가능한 결과의 집합, 사건 A는 그 부분집합이다. 확률은 사건의 불확실성을 0~1로 표현한다. P(Ω)=1이며 서로 배반인 사건의 확률은 합할 수 있다. 유한한 결과 x_i에 대해 p_i≥0, Σp_i=1이면 categorical distribution이다.

예: 4개 token 후보 A,B,C,D에 p=[0.5,0.25,0.15,0.1]을 부여한다. A 또는 C가 선택될 확률은 0.65다. 이 확률은 모델이 부여한 분포이지 현실의 진실 확률을 보장하지 않는다.

<br>

## 조건부 확률

A가 발생했다는 정보를 얻으면 비교할 표본공간이 A로 제한된다. 이때 B의 확률은

~~~math
P(B\mid A)=\frac{P(A\cap B)}{P(A)},\qquad P(A)>0
~~~

이다. 전체 확률 질량 1이던 공간을 A 내부 질량 P(A)로 축소했으므로 다시 합이 1이 되도록 정규화한다.

~~~math
P(A\cap B)=P(B\mid A)P(A)=P(A\mid B)P(B)
~~~

양쪽 조건부 확률을 모두 쓰려면 $P(A)>0$에 더해 $P(B)>0$이어야 한다. 마지막 등식을 $P(B)$로 나누면 베이즈 정리를 얻는다.

~~~math
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}
~~~

<br>

## Base rate

위험 요청 비율 1%, detector가 위험 요청을 잡을 확률 90%, 정상 요청에서 잘못 경보할 확률 5%라고 가정한다. 10,000개 중 위험 100개, 경보 90개. 정상 9,900개 중 495개가 오경보다. 전체 경보 585개 중 실제 위험은 90개이므로 약 15.4%다. 민감도 90%는 경보가 맞을 확률 90%라는 뜻이 아니다. posterior는 prior와 false-positive rate에도 의존한다.

<br>

## Chain rule과 언어 모델

~~~math
P(x_1,\ldots,x_T)=P(x_1)\prod_{t=2}^{T}P(x_t\mid x_{1:t-1})
~~~

각 조건부 확률을 비율로 쓸 때는 앞부분의 확률이 양수여야 한다. 각 항을 결합확률과 직전 접두사 확률의 몫으로 쓰면 이웃한 분자와 분모가 지워지고 전체 결합확률만 남는다. 독립성 가정은 필요하지 않다. Autoregressive LM은 오른쪽 conditional distribution을 근사한다. greedy로 얻은 각 단계의 국소 최대값이 전체 시퀀스 확률의 전역 최대값을 보장하지 않는다.

예: 첫 token A 확률 .6, B .4. A 다음 최선의 token 확률 .5, B 다음 최선의 token 확률 .95. greedy 경로 joint=.3, 다른 경로 joint=.38. 탐색과 모델 확률은 별개 문제다.

<br>

## 기대값, 분산, 결정

기대값은 확률 가중 평균 E[X]=Σp_i x_i. 분산 E[(X-E[X])²]는 평균 주변의 제곱 편차를 측정한다. 기대값이 같아도 tail risk는 다를 수 있다. latency 평균만으로 p99를 추정하지 않는다.

행동 a의 비용 L(a,y)가 상태 y에 따라 다를 때 최적 행동은 조건부 기대 비용을 최소화한다. 이는 최대 확률 상태를 선택하는 것과 항상 같지 않다.

후속: [Softmax와 CE](07-softmax-cross-entropy.md), [LLM language modeling](../llm/01-language-modeling.md), [Decision theory](../decision/01-decision-theory.md).

<br>

## 독립과 배반은 다르다

독립이면 P(A∩B)=P(A)P(B)다. 배반이면 A∩B=∅이다. 확률이 모두 양수인 배반 사건은 독립일 수 없다. P(A∪B)=P(A)+P(B)-P(A∩B)에서 겹친 영역을 한 번 빼는 이유는 두 번 더했기 때문이다. Bayes 식에는 P(B)>0이 필요하다. P(B)=P(B|A)P(A)+P(B|Aᶜ)P(Aᶜ)는 전체확률 법칙이다(조건부 확률이 정의되는 경우). [확률변수와 분포](probability-statistics/01-random-variables.md).

<br>

<!-- lesson-nav:start -->
[이전: 단위와 성장률](05-numbers-units-growth.md) · [수학 목차](README.md) · [다음: Softmax와 교차 엔트로피](07-softmax-cross-entropy.md)
<!-- lesson-nav:end -->
