# Gaussian Error Linear Unit (가우시안 오차 선형 유닛, GELU)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

입력을 무조건 자르는 대신 표준정규분포의 누적확률 Φ(x)를 통과 비율로 사용한다. 표준정규 확률변수 Z에서 x를 Z≤x일 때만 통과시키는 무작위 gate의 기대값이 xΦ(x)다. 이것은 설계 직관이며 실제 활성화에서 난수를 뽑는다는 뜻은 아니다.

<br>

## 식과 그래프

~~~math
f(x)=x\Phi(x),\quad f'(x)=\Phi(x)+x\phi(x)
~~~

[표준정규분포](../probability-statistics/06-distribution-parameters.md)의 대칭성에서 $\Phi(-x)=1-\Phi(x)$다. 따라서 $f(-x)=-x+x\Phi(x)=f(x)-x$이고 두 출력의 차는 정확히 $x$다. 원점 왼쪽의 얕은 골은 음수 입력의 크기와 통과 확률이 반대 방향으로 움직인 결과다. $x=-2$에서 $\Phi(-2)$는 약 0.0228이고 $2\phi(-2)$는 약 0.108이어서 기울기는 약 −0.0852다. 원점에서는 0.5이므로 그 사이에서 기울기의 부호가 바뀐다.

![gelu의 이론 함수 그래프](../assets/activation-gelu.svg)

가로축은 실수 입력, 세로축은 함수값이다.

<br>

## 골이 한 곳에만 생기는 이유

$\phi'(x)=-x\phi(x)$이고 $\Phi'(x)=\phi(x)$이므로 한 번 더 미분하면 $f''(x)=(2-x^2)\phi(x)$다. 따라서 $f'$는 $-\sqrt2$ 왼쪽에서 감소하고 $-\sqrt2$부터 0까지 증가한다. 왼쪽 끝 $x\to-\infty$에서 $\Phi(x)$와 $x\phi(x)$는 모두 0으로 가므로 감소 구간에서 $f'$는 음수다. 이후 엄격히 증가해 원점에서 1/2이 되므로 정확히 한 번 0을 지난다. 양수 구간에서는 $\Phi(x)$와 $x\phi(x)$가 모두 양수다. 따라서 그 한 점이 전역 최솟점이다.

<br>

## 계산에서의 의미

x=-1이면 약 -0.159, x=1이면 약 0.841. Φ는 누적분포, φ는 정규밀도다. 음수 일부도 통과한다.


원전: [논문](https://arxiv.org/abs/1606.08415). [비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 밀도와 누적확률을 연결한다

~~~math
\phi(x)=\frac{e^{-x^2/2}}{\sqrt{2\pi}},\quad
\Phi(x)=\int_{-\infty}^{x}\phi(t)\,dt
~~~

φ(파이)는 밀도, Φ(대문자 파이)는 누적확률이다. 곱의 미분과 기본정리에서 GELU′=Φ+xφ가 나온다. x=0에서 f=0, f′=0.5이며 x=-2에서는 도함수가 음수다. exact CDF와 tanh 근사식은 서로 다른 수치 구현이다. [정규분포](../probability-statistics/01-random-variables.md).

<br>

<!-- lesson-nav:start -->
[이전: ELU](elu.md) · [상위 목차](README.md) · [다음: SiLU](silu.md)
<!-- lesson-nav:end -->
