# 확률과 통계 (Probability and Statistics)

[수학 목차](../README.md)

확률은 가정한 모델이 결과에 부여하는 불확실성, 통계는 관측한 데이터로부터 그 모델과 수량을 추론하는 방법이다.

- [사건, 조건부 확률과 베이즈 정리](../06-probability-from-events.md)
- [지수·로그와 정보량](../00-functions-exponents-logarithms.md)
- [Softmax와 cross entropy](../07-softmax-cross-entropy.md)
- [Decision의 calibration](../../decision/04-calibration.md)

<br>

## 평균, 분산과 공분산

기대값 E[X]는 확률로 가중한 평균이다. 모집단 분산 Var(X)=E[(X-E[X])²]는 편차의 제곱 평균이다. 표준편차는 분산의 제곱근이다. 두 변수의 공분산 Cov(X,Y)=E[(X-μ_X)(Y-μ_Y)]는 평균보다 큰 방향과 작은 방향이 함께 나타나는 경향을 측정한다. 표준편차로 나누면 상관계수 ρ가 된다. 상관이 0이어도 독립이라고 단정할 수 없다.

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

p95 latency는 표본의 약 95%가 이하인 값이다. 평균, 분산, percentile은 서로 대체할 수 없다. 여러 서비스의 p95를 더하면 전체 p95라는 주장도 일반적으로 틀리다. [서비스 SLO](../../architecture/request-lifecycle.md).
