# Rectified Linear Unit (정류 선형 유닛, ReLU)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

양수는 그대로 보존하고 음수는 0으로 제거한다. 양수의 gradient는 1이라 sigmoid처럼 포화되지 않는다. 음수 영역에서 gradient가 0이라 뉴런이 학습 중 비활성화될 수 있다.

<br>

## 식과 그래프

~~~math
f(x)=\max(0,x),\quad f'(x)=\begin{cases}0&x<0\\1&x>0\end{cases}
~~~

x는 활성화 함수에 들어오는 실수 점수다. f(x)는 출력, f′(x)는 입력 변화에 대한 출력 변화율이다.

![relu의 이론 함수 그래프](../assets/activation-relu.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

x=-2이면 0, x=2이면 2다. x=0에서는 일반적 의미의 미분이 없으며 구현이 선택한 값을 사용한다.

활성화 함수는 행렬 변환 사이에 놓여 비선형 관계를 표현한다. 구체적인 모델에서의 선택은 학습 결과와 kernel 구현, 정밀도에 의존한다.

원전: [논문](https://proceedings.mlr.press/v15/glorot11a.html). [비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).
