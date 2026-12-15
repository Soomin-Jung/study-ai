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

x는 활성화 함수에 들어오는 실수 점수다. f(x)는 출력, f′(x)는 입력 변화에 대한 출력 변화율이다.

![elu의 이론 함수 그래프](../assets/activation-elu.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

α=1,x=-2이면 약 -0.865, 음수 영역 기울기는 α exp(x). 매우 작은 x에서는 기울기가 작아진다.

활성화 함수는 행렬 변환 사이에 놓여 비선형 관계를 표현한다. 구체적인 모델에서의 선택은 학습 결과와 kernel 구현, 정밀도에 의존한다.

원전: [논문](https://arxiv.org/abs/1511.07289). [비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).
