# 신경망은 무엇을 학습하는가

[AI 목차](README.md) · [선형대수](../mathematics/linear-algebra/README.md) · [최적화](../mathematics/optimization/README.md)

<br>

## 사람이 규칙을 정의하는 방식과 데이터로 학습하는 방식

규칙 기반 시스템은 사람이 입력과 출력의 관계를 직접 작성한다. Machine Learning(기계학습, ML)은 매개변수화된 함수의 동작을 데이터와 학습 목표로 조정한다. 표현학습(Representation Learning)은 입력에서 필요한 특징을 어떻게 표현할지도 함께 학습한다.

~~~mermaid
flowchart LR
 D["Data"] --> X["Input tensor"]
 X --> F["Model with parameters"]
 F --> Y["Prediction"]
 Y --> L["Loss"]
 T["Target or learning signal"] --> L
 L --> B["Backpropagation"]
 B --> U["Optimizer update"]
 U -.-> F
~~~

모델의 parameter는 학습 중 바뀌는 변수이고 hyperparameter(하이퍼파라미터)는 학습률, 구조 등 학습 과정의 설정이다. inference에서는 일반적으로 학습된 parameter를 고정하고 입력의 forward를 계산한다.

<br>

## Loss와 일반화

손실 함수가 낮아졌다고 실제 사용 목적이 반드시 달성되는 것은 아니다. 훈련 데이터에 우연히 맞는 관계를 학습한 overfitting(과적합), 실제 입력 분포의 변화, 학습 목표와 사용 목적의 불일치가 원인일 수 있다. 일반화는 훈련에서 보지 못한 데이터에 대해 평가한다.

학습률, weight decay, 데이터 품질, label noise, 모델 용량은 서로 다른 역할을 한다. 검증 데이터로 설정을 선택하고 별도 test 데이터로 성능을 추정해야 과도하게 낙관적인 평가를 줄일 수 있다.

<br>

## 모델의 출력 목적

분류는 class별 score 또는 확률, 생성은 다음 token 분포, 임베딩은 검색에 유용한 표현, 의사결정은 행동 또는 기대 비용을 다룬다. 같은 Transformer backbone이라도 head, loss, attention mask, pooling이 바뀌면 다른 계약을 갖는다.

- [LLM](../llm/README.md)
- [VLM](../vlm/README.md)
- [Pooling과 retrieval](../pooling/README.md)
- [Decision](../decision/README.md)

원전 입문: [Dive into Deep Learning](https://d2l.ai/chapter_basics/).
