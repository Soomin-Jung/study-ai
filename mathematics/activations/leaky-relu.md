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

x는 활성화 함수에 들어오는 실수 점수다. f(x)는 출력, f′(x)는 입력 변화에 대한 출력 변화율이다.

![leaky-relu의 이론 함수 그래프](../assets/activation-leaky-relu.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

α=0.1이면 x=-2→-0.2, 기울기 0.1. x=2→2, 기울기 1.

활성화 함수는 행렬 변환 사이에 놓여 비선형 관계를 표현한다. 구체적인 모델에서의 선택은 학습 결과와 kernel 구현, 정밀도에 의존한다.

[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).
