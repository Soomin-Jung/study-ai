# 확률변수, 분포, 기대값

[수학 목차](../README.md)

<br>

## 결과에 숫자를 대응시킨다

확률변수 X는 확률적 결과를 숫자로 대응시키는 함수다. 확률질량함수 PMF(Probability Mass Function)는 이산 변수의 각 값에 확률을 부여한다. 확률밀도함수 PDF(Probability Density Function)는 연속 변수에서 구간 면적이 확률을 나타낸다. 누적분포함수 CDF(Cumulative Distribution Function) F(x)=P(X≤x)는 둘 모두 정의할 수 있다.

연속밀도를 갖는 변수에서 P(X=x)=0이어도 밀도 f(x)>0일 수 있다. 밀도는 값당 확률이 아니라 단위 길이당 확률이다. 균등분포 [0,0.5]의 밀도는 2이지만 면적은 1이다.

<br>

## 기대값과 분산을 직접 유도한다

X가 0,1을 각각 확률 1-p,p로 취하면 E[X]=p, E[X²]=p다. μ=E[X]라 하면

~~~math
\operatorname{Var}(X)=E[(X-\mu)^2]
=E[X^2]-2\mu E[X]+\mu^2=E[X^2]-\mu^2
~~~

따라서 Bernoulli(베르누이) 변수의 분산은 p(1-p)다. E[aX+b]=aE[X]+b, Var(aX+b)=a²Var(X)다. 분산의 단위는 원래 단위의 제곱이므로 표준편차는 제곱근을 취한다.

<br>

## 어떤 분포를 사용하는가

| 분포 | 모델링 대상 | 기대값 / 분산 |
|---|---|---|
| Bernoulli(p) | 성공·실패 1회 | p / p(1-p) |
| Binomial(n,p) | 독립 동일 시행의 성공 횟수 | np / np(1-p) |
| Uniform(a,b) | 연속 균등 | (a+b)/2 / (b-a)²/12 |
| Normal(μ,σ²) | 정규밀도 | μ / σ² |
| Exponential(λ) | 상수 hazard의 대기시간 | 1/λ / 1/λ² |

![지수분포 밀도: lambda=1](../assets/math-review-exponential-density.svg)

분포 선택은 가정이다. 실제 latency에 긴 꼬리, burst, mixture가 존재할 수 있으며 정규분포를 무조건 적용하지 않는다. 언어 모델의 다음 토큰은 유한 vocabulary의 categorical 분포를 사용한다.

[조건부 확률](../06-probability-from-events.md) · [통계적 추정](02-statistical-inference.md).

<br>

<!-- lesson-nav:start -->
[이전: 경우의 수와 확률의 기초](00-counting-and-events.md) · [상위 목차](README.md) · [다음: 평균·분산·공분산](04-expectation-and-covariance.md)
<!-- lesson-nav:end -->
