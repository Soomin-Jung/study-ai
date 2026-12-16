# Hyperbolic tangent (쌍곡탄젠트, tanh)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

sigmoid의 입력을 2배로 하고 출력을 확대·이동해 (-1,1)로 보낸다. 0 중심의 부호 있는 출력을 만들지만 양끝에서 gradient가 감소한다.

<br>

## 식과 그래프

~~~math
\tanh x=2\sigma(2x)-1,\quad (\tanh x)'=1-\tanh^2 x
~~~

실수 $x$에서 $\cosh x=(e^x+e^{-x})/2$, $\sinh x=(e^x-e^{-x})/2$를 각각 쌍곡코사인과 쌍곡사인이라 한다. 제곱의 차를 인수분해하면 $(\cosh x+\sinh x)(\cosh x-\sinh x)=e^xe^{-x}=1$이다. 그래서 이 좌표는 쌍곡선 위에 놓인다. 두 번째 좌표를 첫 번째로 나눈 것이 쌍곡탄젠트다. $\cosh x$는 항상 양수라 [일반 탄젠트](../geometry/02-unit-circle-and-identities.md)에서 보았던 수직 점근선이 없다.

![tanh의 이론 함수 그래프](../assets/activation-tanh.svg)

가로축은 실수 입력, 세로축은 함수값이다.

<br>

## 계산에서의 의미

x=0에서 출력 0, 기울기 1이다. x=2에서 약 0.964다.


[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 시그모이드와 관계

~~~math
\tanh x=\frac{e^x-e^{-x}}{e^x+e^{-x}}=2\sigma(2x)-1
~~~

분자와 분모에 e^x를 곱하면 오른쪽 관계를 얻는다. 두 번째 표현을 미분하면 4σ(2x)(1-σ(2x))=1-tanh²x다. 유한 x에서 출력은 (-1,1), 도함수는 원점에서 최대 1이다. tanh는 홀함수이므로 tanh(-x)=-tanh(x)다.

<br>

<!-- lesson-nav:start -->
[이전: Sigmoid](sigmoid.md) · [상위 목차](README.md) · [다음: ReLU](relu.md)
<!-- lesson-nav:end -->
