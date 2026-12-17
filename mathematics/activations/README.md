# 활성화 함수 사전 (Activation functions)

[수학 목차](../README.md) · [공통 원리](../02-activations.md)

선형변환만 이어 붙이면 하나의 선형 또는 affine 변환으로 축약된다. 비선형 함수는 입력에 따라 다른 응답을 가능하게 한다. 아래 각 함수에는 독립 그래프와 계산 해설을 둔다.

- [Step function (계단 함수)](step.md)
- [Sigmoid function (시그모이드 함수)](sigmoid.md)
- [Hyperbolic tangent (쌍곡탄젠트, tanh)](tanh.md)
- [Rectified Linear Unit (정류 선형 유닛, ReLU)](relu.md)
- [Leaky Rectified Linear Unit (누설 정류 선형 유닛, Leaky ReLU)](leaky-relu.md)
- [Exponential Linear Unit (지수 선형 유닛, ELU)](elu.md)
- [Gaussian Error Linear Unit (가우시안 오차 선형 유닛, GELU)](gelu.md)
- [Sigmoid Linear Unit (시그모이드 선형 유닛, SiLU)](silu.md)
- [GLU, SwiGLU 및 FFN 게이트](gated-ffn.md)

<br>

## 같은 입력에서 출력과 기울기를 구별하기

$x=0$에서 ReLU, GELU, SiLU는 모두 0을 출력한다. 그런데 ReLU는 왼쪽과 오른쪽 기울기가 0과 1이고, 나머지 두 함수는 미분값이 1/2이다. 이 차이는 어디서 생길까?

$g(x)=x\,a(x)$에서 통과 비율 $a$가 0에서 연속이면 $[g(h)-g(0)]/h=a(h)$이므로 $g'(0)=a(0)$이다. 표준정규 누적확률과 로지스틱 함수는 모두 원점에서 1/2이다. 반면 계단 함수는 불연속이어서 같은 결론을 낼 수 없다. 이 계산은 통과 비율까지 미분할 필요 없이 경계에서의 차이를 보여 준다.

함수 비교에서는 출력뿐 아니라 도함수, 포화, 부호, 학습 목표 및 연산 비용을 같이 해석한다.

[미분 공식 유도](../calculus/04-derivative-rules.md) · [정규분포](../probability-statistics/01-random-variables.md). 표기된 목록의 순서가 각 장의 하단 이동 순서다.

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 계단 함수](step.md)
<!-- lesson-nav:end -->
