# Leaky Rectified Linear Unit (누설 정류 선형 유닛, Leaky ReLU)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

음수 영역의 gradient도 작게 남기려는 설계다. 음수 입력을 완전히 없애지 않는다. α는 고정된 양의 작은 계수이며 학습형 PReLU와 구분한다.

<br>

## 식과 그래프

~~~math
f(x)=\max(x,\alpha x),\quad 0<\alpha<1
~~~

음수 $x$에서는 양의 계수 $\alpha<1$로 곱하면 0에 더 가까워져 $\alpha x>x$가 된다. 양수에서는 반대다. 그래서 두 값 중 큰 쪽을 택하는 식이 두 직선을 정확히 이어 준다. $\alpha>1$로 바꾸면 큰 쪽이 뒤바뀌어 같은 분기 설명을 적용할 수 없다. $0<\alpha<1$에서는 양쪽이 모두 엄격히 증가해 출력 $y<0$이면 $y/\alpha$, 그 밖에는 $y$로 입력을 복원할 수 있다. 작은 $\alpha$는 음수 쪽 복원 오차도 $1/\alpha$배 키운다.

![leaky-relu의 이론 함수 그래프](../assets/activation-leaky-relu.svg)

가로축은 실수 입력, 세로축은 함수값이다.

<br>

## 계산에서의 의미

α=0.1이면 x=-2→-0.2, 기울기 0.1. x=2→2, 기울기 1.


[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 계수와 미분

x<0에서 f′=α, x>0에서는 1이다. 0<α<1이면 원점에서 두 값이 달라 고전적 도함수가 없다. α가 0에 접근하면 ReLU, 1에 접근하면 identity(항등함수)에 가까워진다. α=0.1을 사용한 위 예시 그래프와 모델에서 실제 선택된 α는 구분한다. 학습 가능한 α를 쓰는 PReLU는 파라미터에 대한 gradient도 필요하다.

<br>

<!-- lesson-nav:start -->
[이전: ReLU](relu.md) · [상위 목차](README.md) · [다음: ELU](elu.md)
<!-- lesson-nav:end -->
