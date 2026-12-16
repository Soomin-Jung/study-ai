# Sigmoid Linear Unit (시그모이드 선형 유닛, SiLU)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

자기 자신의 sigmoid를 gate로 사용한다. x의 부호와 크기를 일정 부분 보존하면서 입력에 따라 부드럽게 조절한다. Swish의 β=1 형태와 같다.

<br>

## 식과 그래프

~~~math
f(x)=x\sigma(x),\quad f'(x)=\sigma(x)+x\sigma(x)(1-\sigma(x))
~~~

곱을 미분할 때 첫 항은 입력 자체의 변화, 둘째 항은 통과 비율 변화가 만드는 기여다. $x<0$에서는 두 항의 부호가 반대다. $\sigma(x)=e^x/(1+e^x)$를 넣으면 도함수의 부호는 $1+e^x+x$의 부호와 같다. 이 식의 도함수는 $1+e^x>0$이고 −2에서는 음수, −1에서는 양수이므로 [중간값 정리](../calculus/00-limits-and-continuity.md)에 의해 그 사이에 영점이 정확히 하나다. 그림에서 왼쪽의 얕은 골이 이 최솟값이다.

![silu의 이론 함수 그래프](../assets/activation-silu.svg)

가로축은 실수 입력, 세로축은 함수값이다.

<br>

## 계산에서의 의미

x=-1이면 약 -0.269, x=1이면 약 0.731. 음수 일부에서 도함수가 음수이며 단조 증가 함수는 아니다.


원전: [논문](https://arxiv.org/abs/1710.05941). [비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 부호와 도함수

σ(x)>0이므로 유한 x의 출력 부호는 x와 같다. f′=σ(x)[1+x(1-σ(x))]에서 x=-2면 괄호가 음수가 되어 도함수가 음수다. x=0에서 f′=0.5이고 x→∞에서 f′→1이다. Swish의 β가 변하면 gate의 기울기도 변한다. 원전 SiLU: [Elfwing et al.](https://arxiv.org/abs/1702.03118).

<br>

<!-- lesson-nav:start -->
[이전: GELU](gelu.md) · [상위 목차](README.md) · [다음: GLU와 SwiGLU](gated-ffn.md)
<!-- lesson-nav:end -->
