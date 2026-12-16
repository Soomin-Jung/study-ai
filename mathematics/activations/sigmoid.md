# Sigmoid function (시그모이드 함수)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

실수 점수를 (0,1) 범위로 보낸다. odds를 exp(x)로 놓고 p/(1-p)=exp(x)를 p에 대해 풀면 1/(1+exp(-x))가 된다. 양 끝에서는 포화되어 gradient가 작다.

<br>

## 식과 그래프

~~~math
\sigma(x)=\frac1{1+e^{-x}},\quad \sigma'(x)=\sigma(x)(1-\sigma(x))
~~~

x는 함수 입력인 실수 점수다. 출력과 도함수는 서로 다른 수량이다.

![sigmoid의 이론 함수 그래프](../assets/activation-sigmoid.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

x=0이면 0.5, 기울기는 0.25다. x=5에서는 약 0.9933이고 기울기는 약 0.00665다.


[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 미분을 직접 전개한다

σ(x)=(1+e^(-x))^(-1)이므로 연쇄법칙으로

~~~math
\sigma'(x)=\frac{e^{-x}}{(1+e^{-x})^2}
=\sigma(x)(1-\sigma(x))
=\frac14-(\sigma(x)-\frac12)^2
~~~

이다. 마지막 식으로 최대 기울기가 1/4임을 알 수 있다. 유한 실수 입력에서는 0<σ<1이다. 이진 확률 예측에서는 logit과 sigmoid를 함께 쓰지만 hidden feature의 sigmoid가 반드시 보정된 확률이라는 뜻은 아니다. 극단적인 logit은 안정적인 logits 기반 loss로 처리한다.

<br>

<!-- lesson-nav:start -->
[이전: 계단 함수](step.md) · [상위 목차](README.md) · [다음: Tanh](tanh.md)
<!-- lesson-nav:end -->
