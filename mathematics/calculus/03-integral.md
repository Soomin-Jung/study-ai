# 적분: 작은 변화의 누적

[목차](README.md)

<br>

## 속도에서 이동량으로

시간 t에 따른 속도가 v(t)라면 짧은 구간 Δt 동안 이동량은 약 v(t)Δt다. 여러 구간을 더하고 구간 폭을 0에 가깝게 줄이는 극한이 정적분이다.

~~~math
\int_a^b v(t)\,dt=\lim_{n\to\infty}\sum_{i=1}^n v(t_i)\Delta t
~~~

v가 일정한 3 m/s이고 0~4초 동안 움직이면 면적 3×4=12m다. 속도가 음수가 되면 부호가 있는 이동량이 감소한다. 총 이동 거리는 |v|의 적분을 사용한다.

![곡선 아래 누적량](../assets/integral-area.svg)

<br>

## 미분과 적분은 어떻게 연결되는가

v(t)=2t라면 위치 변화 함수 F(t)=t²를 생각할 수 있다. F′(t)=2t이므로 0~3초 동안 위치 변화는 F(3)-F(0)=9다. 적분과 미분이 연결되는 핵심은 미적분학의 기본정리다. 연속함수 v에 대해 누적함수 F(x)=∫ₐˣ v(t)dt의 미분은 v(x)다.

<br>

## AI에서의 적분

연속 확률분포는 개별 점에 확률을 직접 할당하기보다 확률밀도를 사용한다. 예를 들어 밀도 f(x)가 있을 때 구간 [a,b]의 확률은 ∫ₐᵇ f(x)dx다. 밀도 자체가 1보다 클 수 있지만 전체 면적은 1이다.

GELU(Gaussian Error Linear Unit, 가우시안 오차 선형 유닛)의 Φ(x)는 표준정규분포의 누적분포함수이며, 밀도를 -∞부터 x까지 적분해 얻는다. [활성화 함수](../02-activations.md), [공학수학](../engineering-math/README.md).

<br>

## 구간과 부정적분

위 리만합은 Δt=(b-a)/n인 균등 분할과 각 구간 안의 표본점 t_i를 가정한다. 정적분은 구간에 대한 값이고 부정적분은 도함수가 같은 함수들의 집합을 +C로 표현한다. v(t)=2t에서 ∫v(t)dt=t²+C다. 전송률 B(t)의 단위가 byte/s이면 ∫B(t)dt는 byte로 계산된다. [물리 경로](../../hardware/interconnect/08-path-budget.md).

<br>

<!-- lesson-nav:start -->
[이전: 미분 공식 유도](04-derivative-rules.md) · [상위 목차](README.md) · [다음: 자연상수와 지수·로그의 미적분](06-exp-log-calculus.md)
<!-- lesson-nav:end -->
