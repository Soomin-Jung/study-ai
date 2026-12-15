# Sigmoid function (시그모이드 함수)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

실수 점수를 0~1 범위로 보낸다. odds를 exp(x)로 놓고 p/(1-p)=exp(x)를 p에 대해 풀면 1/(1+exp(-x))가 된다. 양 끝에서는 포화되어 gradient가 작다.

<br>

## 식과 그래프

~~~math
\sigma(x)=\frac1{1+e^{-x}},\quad \sigma'(x)=\sigma(x)(1-\sigma(x))
~~~

x는 활성화 함수에 들어오는 실수 점수다. f(x)는 출력, f′(x)는 입력 변화에 대한 출력 변화율이다.

![sigmoid의 이론 함수 그래프](../assets/activation-sigmoid.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

x=0이면 0.5, 기울기는 0.25다. x=5에서는 약 0.9933이고 기울기는 약 0.00665다.

활성화 함수는 행렬 변환 사이에 놓여 비선형 관계를 표현한다. 구체적인 모델에서의 선택은 학습 결과와 kernel 구현, 정밀도에 의존한다.

[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).
