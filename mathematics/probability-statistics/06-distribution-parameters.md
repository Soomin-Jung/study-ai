# 확률분포의 모양과 매개변수

[수학 목차](../README.md) · [확률변수](01-random-variables.md)

<br>

## 정규분포의 평균은 위치를 바꾼다

정규분포 N(μ,σ²)의 μ는 평균, σ>0은 표준편차다. 밀도는

~~~math
f(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}
~~~

이다. x에서 μ를 빼므로 μ가 2로 바뀌면 전체 그래프가 오른쪽으로 2 이동한다.

![평균 0과 평균 2, 표준편차는 동일](../assets/atlas-normal-mean.svg)

<br>

## 표준편차는 폭과 높이를 함께 바꾼다

![표준편차 0.5, 1, 2 비교](../assets/atlas-normal-std.svg)

σ가 작으면 평균 주변에 집중되어 좁고 높다. σ가 크면 넓고 낮다. 밀도 곡선 아래 면적은 모두 1이어야 한다. 식의 1/σ가 필요한 이유다. 밀도 값은 구간의 확률 그 자체가 아니므로 1보다 높을 수도 있다.

z=(x-μ)/σ를 계산하면 x가 평균에서 표준편차 몇 배 떨어져 있는지 알 수 있다. X가 N(μ,σ²)일 때 Z=(X-μ)/σ는 표준정규분포다. 임의 분포를 표준화한다고 자동으로 정규분포가 되는 것은 아니다.

<br>

## 밀도와 누적확률의 차이

![표준정규분포 밀도](../assets/normal-density.svg)

![표준정규분포 누적확률](../assets/atlas-normal-cdf.svg)

밀도 φ(x)는 한 지점의 높이, 누적분포 Φ(x)는 -∞부터 x까지의 면적이다. x=0에서 Φ(0)=0.5다. GELU=xΦ(x)는 이 누적확률을 gate로 사용한다. φ(x)와 Φ(x)를 혼동하지 않는다.

<br>

## 지수분포의 rate

![지수분포 rate 변화](../assets/atlas-exponential-rate.svg)

지수분포의 λ>0는 rate다. x≥0에서 f(x)=λe^(-λx), 평균 1/λ이다. λ가 두 배면 평균 대기시간이 절반이다. 정규분포와 달리 음수 영역에는 확률질량이 없다. 실제 요청 도착 간격이 반드시 지수분포인 것은 아니며 검증해야 한다.

[활성화 함수 GELU](../activations/gelu.md) · [통계적 추정](02-statistical-inference.md).

<br>

<!-- lesson-nav:start -->
[이전: 정보이론](03-information-theory.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
