# Sigmoid Linear Unit (시그모이드 선형 유닛, SiLU)

[활성화 함수 목차](README.md) · [미분](../calculus/01-derivative.md)

<br>

## 왜 이 형태인가

자기 자신의 sigmoid를 gate로 사용한다. x의 부호와 크기를 일정 부분 보존하면서 입력에 따라 부드럽게 조절한다. Swish의 β=1 형태와 같다.

<br>

## 식과 그래프

~~~math
f(x)=x\sigma(x),\quad f'(x)=\sigma(x)+x\sigma(x)(1-\sigma(x))
~~~

x는 활성화 함수에 들어오는 실수 점수다. f(x)는 출력, f′(x)는 입력 변화에 대한 출력 변화율이다.

![silu의 이론 함수 그래프](../assets/activation-silu.svg)

가로축 x는 입력, 세로축은 출력이다. 모델의 실제 activation 분포가 아니다.

<br>

## 계산에서의 의미

x=-1이면 약 -0.269, x=1이면 약 0.731. 음수 일부에서 도함수가 음수이며 단조 증가 함수는 아니다.

활성화 함수는 행렬 변환 사이에 놓여 비선형 관계를 표현한다. 구체적인 모델에서의 선택은 학습 결과와 kernel 구현, 정밀도에 의존한다.

원전: [논문](https://arxiv.org/abs/1710.05941). [비선형성의 공통 원리](../02-activations.md) · [게이트 구조](gated-ffn.md).
