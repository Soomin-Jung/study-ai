# 경사하강법에서 AdamW까지

[수학 목차](../README.md)

<br>

## 가장 빠른 방향을 어떻게 구하나

일차 근사 ΔL≈gᵀδ에서 g=∇L이다. 같은 길이 ||δ||=r에서 Cauchy–Schwarz 부등식으로 gᵀδ≥-||g||r이다. g≠0일 때 δ=-r g/||g||가 등호를 만족한다. 이 때문에 Euclidean metric에서 음의 gradient 방향이 국소적으로 가장 가파른 하강 방향이다. g=0에서는 일차 근사로 방향을 결정할 수 없다.

L=w²/2, w₀=2라면 w_t=(1-η)^t w₀이다. |1-η|<1일 때 수렴한다.

![학습률에 따른 경사하강 궤적](../assets/math-review-gd.svg)

그림은 η=0.2의 반복이다. η=2.5에서는 multiplier -1.5라 부호가 바뀌며 크기가 증가한다. 다변수 양의 정부호 이차함수 L=wᵀHw/2는 고유기저에서 각 방향 multiplier가 1-ηλ_i가 된다. 모든 방향이 수렴하려면 0<η<2/λ_max이다.

<br>

## Momentum과 Adam

Momentum은 과거 gradient를 누적하여 지속되는 방향을 강화한다. EMA(Exponential Moving Average, 지수이동평균) m_t=βm_(t-1)+(1-β)g_t를 펼치면 최근 gradient 가중치가 (1-β)β^k다. m₀=0이고 일정 g라면 m_t=(1-β^t)g여서 초기값 편향을 보정할 이유가 생긴다.

Adam은 m_t와 v_t의 EMA(gradient 제곱)를 각각 계산하고 초기 편향을 보정한다. 업데이트는 η m̂_t/(√v̂_t+ε)를 빼는 좌표별 적응 방식이다. v는 분산이 아니라 second raw moment의 추정이다. 예를 들어 첫 gradient g=4이면 보정 m̂=4,v̂=16이라 ε 무시 시 이동량은 η다. g=-2인 다른 좌표는 반대 방향으로 η 이동한다.

AdamW는 weight decay를 gradient의 adaptive scaling과 분리하여 θ←(1-ηλ)θ-ηm̂/(√v̂+ε) 형태로 적용한다. λ는 decay 계수다. 구현마다 순서와 옵션이 다를 수 있다. loss에 L2 penalty를 넣으면 adaptive gradient 처리의 대상이 되어 일반적으로 동일하지 않다.

원전: [Adam](https://arxiv.org/abs/1412.6980), [AdamW](https://arxiv.org/abs/1711.05101).

<br>

<!-- lesson-nav:start -->
[상위 목차](README.md) · [다음: Muon](02-muon.md)
<!-- lesson-nav:end -->
