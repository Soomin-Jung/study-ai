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

가로축의 음수 전체가 한 점 0으로 보내지므로 출력만 보고 음수 입력을 되찾을 수 없다. $x$가 0과 다르면 충분히 작은 변화는 같은 직선 위에 남는다. 반면 원점에서는 오른쪽으로 $h$만큼 갈 때 출력 차가 $h$, 왼쪽에서는 0이다. 이를 각각 $h$로 나누면 1과 0이다. 그림의 모서리가 바로 이 차이다.

![relu의 이론 함수 그래프](../assets/activation-relu.svg)

가로축은 실수 입력, 세로축은 함수값이다.

<br>

## 계산에서의 의미

x=-2이면 0, x=2이면 2다. x=0에서는 일반적 의미의 미분이 없으며 구현이 선택한 값을 사용한다.


원전: [논문](https://proceedings.mlr.press/v15/glorot11a.html). [비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).

<br>

## 절단과 선형 구간

ReLU는 음수 구간과 양수 구간 각각에서 선형이지만 전체 함수는 선형이 아니다. f(-1)+f(1)=1이나 f(0)=0이기 때문이다. x=0의 왼쪽 기울기 0과 오른쪽 기울기 1이 다르다. 볼록함수의 부분기울기란 이 점을 지나면서 그래프 위로 올라가지 않는 직선의 기울기다. $sx\le\max(0,x)$가 모든 $x$에서 성립하려면 양수 쪽에서 $s\le1$, 음수 쪽에서 $s\ge0$이어야 한다. 따라서 허용 범위는 [0,1]이고 라이브러리는 그중 값을 선택할 수 있다. 양수에서 도함수가 1이어도 weight 행렬과 전체 계산 그래프 때문에 gradient 소실이 완전히 사라지는 것은 아니다.

<br>

<!-- lesson-nav:start -->
[이전: Tanh](tanh.md) · [상위 목차](README.md) · [다음: Leaky ReLU](leaky-relu.md)
<!-- lesson-nav:end -->
