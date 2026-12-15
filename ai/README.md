# AI fundamentals

[홈](../README.md) · [수학](../mathematics/README.md) · [LLM](../llm/README.md)

모델은 입력을 출력으로 변환하는 매개변수화된 함수다. 데이터에서 좋은 파라미터를 찾는 과정이 학습이며, 학습된 파라미터로 출력을 계산하는 과정이 추론이다. 학습의 목적은 훈련 데이터를 완벽히 재현하는 것과 다르다. 평가 데이터로 일반화를 확인해야 한다.

## 신경망의 근본 구조

~~~math
h=\phi(Wx+b),\qquad
\theta^*=\arg\min_\theta\frac1N\sum_{i=1}^N L(f_\theta(x_i),y_i)
~~~

W는 입력 특징을 혼합하고 b는 기준 위치를 이동한다. 비선형 함수 φ는 여러 affine layer가 하나로 합쳐지는 제약을 벗어나게 한다. loss는 출력이 목적에 얼마나 부합하는지 수량화하고 gradient는 각 파라미터의 국소 변화 방향을 알려준다. 역전파는 연쇄법칙을 통해 gradient를 계산한다. optimizer는 이를 사용해 파라미터를 갱신한다.

- [함수, 미분과 gradient](../mathematics/01-functions-calculus.md)
- [활성화 함수와 비선형성](../mathematics/02-activations.md)
- [확률과 손실](../mathematics/04-probability-normalization.md)

## 학습 패러다임

지도학습은 라벨에 대한 손실, self-supervised 학습은 데이터 내부에서 만든 목표, 강화학습은 행동이 장기 보상에 미치는 영향을 학습한다. 생성, 분류, 표현, 의사결정은 출력 계약과 학습 목표에 따라 구분되며 같은 backbone을 사용할 수 있다.

| 문제 | 목적의 예 | 연결 |
|---|---|---|
| 다음 토큰 예측 | negative log-likelihood | [LLM](../llm/README.md) |
| 표현 정렬 | contrastive objective | [Pooling](../pooling/README.md) |
| 이미지-언어 | alignment 또는 생성 손실 | [VLM](../vlm/README.md) |
| 행동 선택 | 기대 손실 최소화 또는 기대 보상 최대화 | [Decision](../decision/README.md) |

추가 학습 항목: 일반화, regularization, optimizer, initialization, gradient flow, scaling law, post-training, RL/MDP. 아직 독립 심화 장으로 모두 검증된 것은 아니다.

<br>

[표현 학습과 신경망](learning-and-representation.md)
