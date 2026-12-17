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

오즈는 사건이 일어날 확률을 일어나지 않을 확률로 나눈 값이다. $p/(1-p)=e^x$의 양변에 $1-p$를 곱한 뒤 $p$를 모으면 $p(1+e^x)=e^x$다. 나누고 분자와 분모에 $e^{-x}$를 곱하면 위 식을 얻는다. $x$에 같은 양을 더하면 오즈는 일정 배율로 늘지만 확률은 1을 넘지 못한다. 또한 $\sigma(-x)=1-\sigma(x)$이므로 원점 양쪽의 출력 합은 항상 1이다.

![sigmoid의 이론 함수 그래프](../assets/activation-sigmoid.svg)

가로축은 실수 입력, 세로축은 함수값이다.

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

이다. 마지막 식으로 최대 기울기가 1/4임을 알 수 있다. 유한 실수 입력에서는 0<σ<1이다. 이진 확률 예측에서는 logit과 sigmoid를 함께 쓰지만 hidden feature의 sigmoid가 반드시 보정된 확률이라는 뜻은 아니다. 그렇다면 포화되면 언제나 학습 신호가 작을까? $p=\sigma(x)$와 정답 $y\in\{0,1\}$에서 제곱 손실 $(p-y)^2/2$를 미분하면 $(p-y)p(1-p)$다. 이진 교차 엔트로피는 다르다.

~~~math
\frac{d}{dx}[-y\ln p-(1-y)\ln(1-p)]
=\left(-\frac yp+\frac{1-y}{1-p}\right)p(1-p)=p-y.
~~~

$y=1$인데 $p$가 0에 가까우면 앞의 미분값은 0으로, 뒤의 미분값은 $-1$로 간다. 활성화 함수의 기울기만 보고 전체 손실의 기울기를 추측하면 이 차이를 놓친다. 위 계산은 $0<p<1$에서 한 유도다. 실제 계산에서는 [점수에서 로그 확률을 직접 구하는 방식](../07-softmax-cross-entropy.md)으로 반올림된 0을 분모에 넣는 일을 피한다.

<br>

<!-- lesson-nav:start -->
[이전: 계단 함수](step.md) · [상위 목차](README.md) · [다음: Tanh](tanh.md)
<!-- lesson-nav:end -->
