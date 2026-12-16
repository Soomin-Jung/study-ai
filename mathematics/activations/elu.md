# Exponential Linear Unit (지수 선형 유닛, ELU)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

음수 영역에서 부드럽게 음의 값으로 포화하도록 만든다. 양수는 그대로 두고 음수에서 exp를 사용한다. α=1일 때 원점 양쪽 미분값이 1로 일치한다.

<br>

## 식과 그래프

~~~math
f(x)=\begin{cases}x&x>0\\\alpha(e^x-1)&x\le0\end{cases}
~~~

음수 쪽을 $ae^x+b$로 가정하면 원점에서 양수 쪽과 만나기 위해 $a+b=0$이어야 한다. 또 왼쪽 끝에서 $e^x$가 사라지므로 원하는 포화값이 $-\alpha$라면 $b=-\alpha$다. 이 두 조건으로 $a=\alpha$까지 정해진다. 그림에서는 $\alpha=1$이라 음의 방향으로 갈수록 −1에 접근하되 유한한 입력에서는 도달하지 않는다.

![elu의 이론 함수 그래프](../assets/activation-elu.svg)

가로축은 실수 입력, 세로축은 함수값이다.

<br>

## 계산에서의 의미

α=1,x=-2이면 약 -0.865, 음수 영역 기울기는 α exp(x). 매우 큰 음수 x에서는 기울기가 작아진다.


원전: [논문](https://arxiv.org/abs/1511.07289). [비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 원점과 포화

x<0에서 f′=αe^x, x>0에서 1이다. α>0일 때 x→-∞이면 출력은 -α에 접근한다. α=1이면 양쪽 기울기가 1로 일치해 원점에서 미분 가능하며 α≠1이면 일반적으로 그렇지 않다. 그림은 α=1이다. ELU의 음수 포화와 ReLU의 음수 완전 차단은 다른 동작이다.

<br>

<!-- lesson-nav:start -->
[이전: Leaky ReLU](leaky-relu.md) · [상위 목차](README.md) · [다음: GELU](gelu.md)
<!-- lesson-nav:end -->
