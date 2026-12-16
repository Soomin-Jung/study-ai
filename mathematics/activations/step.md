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

x는 함수 입력인 실수 점수다. 출력과 도함수는 서로 다른 수량이다.

![step의 이론 함수 그래프](../assets/activation-step.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

x가 -0.1에서 0.1로 바뀌면 출력은 0에서 1로 바뀐다. 연속적인 학습 신호를 잃는다.


[비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 왜 원점에서는 도함수가 없는가

x=0에서 f(0)=1이다. h>0이면 (f(h)-f(0))/h=0이지만 h<0이면 -1/h가 양의 무한대로 증가한다. 따라서 양쪽 차분 극한이 일치하지 않는다. 그림의 빈 원은 포함되지 않는 왼쪽 극한값, 채운 원은 실제 함수값이다. 미분이 가능한 sigmoid는 threshold를 부드럽게 근사하지만 정확히 같은 결정 규칙은 아니다.

<br>

<!-- lesson-nav:start -->
[상위 목차](README.md) · [다음: Sigmoid](sigmoid.md)
<!-- lesson-nav:end -->
