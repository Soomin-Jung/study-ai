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

x는 함수 입력인 실수 점수다. 출력과 도함수는 서로 다른 수량이다.

![gelu의 이론 함수 그래프](../assets/activation-gelu.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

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
