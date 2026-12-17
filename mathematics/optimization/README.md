# 최적화 (Optimization)

[수학 목차](../README.md) · [미적분](../calculus/README.md)

<br>

## 읽는 순서

1. [경사하강법과 AdamW](01-gradient-and-adam.md)
2. [Muon](02-muon.md)

<br>

## 경사하강법은 왜 음의 gradient 방향인가

현재 파라미터 θ에서 작은 이동 δ를 하면 L(θ+δ)≈L(θ)+∇Lᵀδ다. 기울기가 0이 아닐 때 같은 양의 길이를 가진 δ 중 내적을 가장 작게 만드는 방향은 -∇L 방향이다. 따라서 작은 양의 학습률 η를 사용해 θ←θ-η∇L로 이동한다. 이 근사는 국소적이며 큰 step의 성공을 보장하지 않는다.

L(w)=w²/2이면 gradient=w. 한 번 업데이트한 값은 w_new=(1-η)w다. |1-η|<1, 즉 0<η<2일 때 반복하며 0으로 수렴한다. η=0.2는 완만한 감소, η=1은 이 예에서 한 번에 0, η=2.5는 진동하며 발산한다. 복잡한 모델의 최적 η가 1이라는 뜻은 아니다.

![이차 손실의 지형](../assets/optimization-loss.svg)

<br>

## SGD와 momentum

Stochastic Gradient Descent(확률적 경사하강법, SGD)는 전체 데이터 대신 mini-batch의 gradient를 사용한다. 연산 비용을 줄이지만 추정의 잡음이 생긴다. Momentum(모멘텀)은 최근 gradient의 지수이동평균을 사용한다.

~~~math
m_t=\beta m_{t-1}+(1-\beta)g_t,\quad
\theta_{t+1}=\theta_t-\eta m_t
~~~

β는 과거 방향을 유지하는 비율이다. 서로 반대인 gradient가 반복되면 평균에서 일부 상쇄되고 같은 방향은 누적된다. 실제 SGD momentum 구현에는 다른 scale 관례도 있다.

<br>

## Adam과 AdamW

Adaptive Moment Estimation(적응적 모멘트 추정, Adam)은 gradient의 1차 및 2차 raw moment의 지수이동평균을 추정한다.

~~~math
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\quad
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2
~~~

초기값 0 때문에 처음 평균이 작게 추정되므로 m̂=m/(1-β₁ᵗ), v̂=v/(1-β₂ᵗ)로 보정한다. 업데이트는 η m̂/(√v̂+ε)를 뺀다. 최근 gradient의 크기에 따라 좌표별 업데이트를 조절한다. 큰 gradient의 이동량이 언제나 더 작다는 의미는 아니다. 이는 Hessian 역행렬을 계산하는 방법과 같지 않다.

AdamW는 adaptive gradient 처리와 별개로 weight decay를 적용한다. L2 penalty를 loss에 넣고 Adam으로 최적화하는 것과 일반적으로 같지 않다. Weight decay, initialization, gradient clipping, learning-rate schedule은 서로 다른 제어 수단이다.

원전: [Adam (2014)](https://arxiv.org/abs/1412.6980), [AdamW (2017 preprint / 2019 ICLR)](https://arxiv.org/abs/1711.05101). [활성화](../activations/README.md) · [정규화](../normalization/README.md).

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 경사하강법과 AdamW](01-gradient-and-adam.md)
<!-- lesson-nav:end -->
