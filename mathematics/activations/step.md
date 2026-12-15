# Step function (계단 함수)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

0 또는 1로 결정을 내린다. 기준점에서 불연속이고 그 외 도함수는 0이므로 일반적인 역전파에서 유용한 gradient가 전달되지 않는다.

<br>

## 식과 그래프

~~~math
f(x)=\begin{cases}0&x<0\\1&x\ge0\end{cases}
~~~

x는 활성화 함수에 들어오는 실수 점수다. f(x)는 출력, f′(x)는 입력 변화에 대한 출력 변화율이다.

![step의 이론 함수 그래프](../assets/activation-step.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

x가 -0.1에서 0.1로 바뀌면 출력은 0에서 1로 바뀐다. 연속적인 학습 신호를 잃는다.

활성화 함수는 행렬 변환 사이에 놓여 비선형 관계를 표현한다. 구체적인 모델에서의 선택은 학습 결과와 kernel 구현, 정밀도에 의존한다.

[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).
