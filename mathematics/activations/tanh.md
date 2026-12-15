# Hyperbolic tangent (쌍곡탄젠트, tanh)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

sigmoid의 범위를 -1~1로 이동시킨 형태다. 0 중심의 부호 있는 출력을 만들지만 양끝에서 gradient가 감소한다.

<br>

## 식과 그래프

~~~math
\tanh x=2\sigma(2x)-1,\quad (\tanh x)'=1-\tanh^2 x
~~~

x는 활성화 함수에 들어오는 실수 점수다. f(x)는 출력, f′(x)는 입력 변화에 대한 출력 변화율이다.

![tanh의 이론 함수 그래프](../assets/activation-tanh.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

x=0에서 출력 0, 기울기 1이다. x=2에서 약 0.964다.

활성화 함수는 행렬 변환 사이에 놓여 비선형 관계를 표현한다. 구체적인 모델에서의 선택은 학습 결과와 kernel 구현, 정밀도에 의존한다.

[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).
