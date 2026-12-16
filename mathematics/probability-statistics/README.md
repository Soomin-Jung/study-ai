# 확률과 통계 (Probability and Statistics)

[수학 목차](../README.md)

확률은 가정한 모델이 결과에 부여하는 불확실성, 통계는 관측 데이터로부터 모델과 수량을 추론하는 방법이다. 사건과 조건부 확률을 읽고 확률변수와 분포, 추정 및 정보량으로 넘어간다.

<br>

## 읽는 순서

1. [경우의 수와 확률의 기초](00-counting-and-events.md)
2. [확률변수와 분포](01-random-variables.md)
3. [평균·분산·공분산](04-expectation-and-covariance.md)
4. [통계적 추정](02-statistical-inference.md)
5. [우도, 표본화와 추정](05-likelihood-and-sampling.md)
6. [정보이론](03-information-theory.md)
7. [분포의 모양과 매개변수](06-distribution-parameters.md)

<br>

## 분포와 추정을 연결하는 순서

밀도와 누적분포의 관계가 낯설다면 2장 직후에 7장의 그림과 [적분](../calculus/03-integral.md)을 먼저 읽는다. 4장의 표준오차는 3장의 공분산 전개를 사용한다. 5장의 추정은 관측한 자료를 고정하고 모수를 움직이며, 6장의 교차 엔트로피는 자료가 나오는 분포를 고정하고 예측 분포를 움직인다.

[조건부 확률](../06-probability-from-events.md) · [Softmax와 교차 엔트로피](../07-softmax-cross-entropy.md) · [Decision의 calibration](../../decision/04-calibration.md)

<br>

## 평균, 분산과 공분산

기대값 E[X]는 확률로 가중한 평균이다. 모집단 분산 Var(X)=E[(X-E[X])²]는 편차의 제곱 평균이다. 표준편차는 분산의 제곱근이다. 두 변수의 공분산 Cov(X,Y)=E[(X-μ_X)(Y-μ_Y)]는 평균보다 큰 방향과 작은 방향이 함께 나타나는 경향을 측정한다. 두 변수의 표준편차의 곱 σ_Xσ_Y로 나누면 상관계수 ρ가 된다(둘 모두 양수일 때). 상관이 0이어도 독립이라고 단정할 수 없다.

<br>

## 분포와 데이터

Bernoulli(베르누이) 분포는 성공/실패 한 번을 모델링한다. Binomial(이항) 분포는 동일 성공확률의 독립 시행 n번의 성공 횟수다. Normal distribution(정규분포)은 연속 확률분포로 평균과 분산이 위치와 폭을 결정한다.

~~~math
f(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)},\quad \sigma>0
~~~

![표준정규분포 밀도](../assets/normal-density.svg)

μ는 평균, σ는 표준편차다. 밀도 아래 전체 면적이 1이다. GELU에서 쓰는 Φ(x)는 이 밀도의 누적 면적이다.

<br>

## 추정과 서비스 지표

표본 평균은 모집단 평균의 추정량이다. 독립 동일분포라는 가정 하에서 표본 평균의 분산은 σ²/n이다. 표본 분산의 불편 추정에는 n-1을 분모로 사용하는 정의가 있다. 실제 telemetry는 burst, 상관, workload 변화가 있으므로 독립성 가정을 확인한다.

p95 latency는 누적비율 95%에 해당하는 분위수이며 표본 계산 방식에 따라 달라질 수 있다. 평균, 분산, percentile은 서로 대체할 수 없다. 여러 서비스의 p95를 더하면 전체 p95라는 주장도 일반적으로 틀리다. [서비스 SLO](../../architecture/request-lifecycle.md).

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 경우의 수와 확률](00-counting-and-events.md)
<!-- lesson-nav:end -->
