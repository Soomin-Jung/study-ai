# EAGLE에서 EAGLE-3까지: Hidden feature를 이용한 Draft

[목차](README.md) · [LLM의 표현](../../ai/learning-and-representation.md) · [선형대수](../../mathematics/linear-algebra/README.md)

<br>

## EAGLE (2024-01): 토큰보다 Feature를 예측할 수 있을까

EAGLE(Extrapolation Algorithm for Greater Language-model Efficiency, 언어 모델 효율 향상을 위한 외삽 알고리즘)은 target의 LM head 직전 feature를 재사용한다. 원전의 문제의식은 token sequence보다 feature-level autoregression이 다루기 쉬울 수 있지만, 다음에 어떤 token을 샘플링했는지 모르면 미래 feature가 불확실하다는 것이다.

예를 들어 현재 문맥에서 가능한 다음 token이 두 종류라면 그 다음 hidden state도 어느 token을 실제로 넣었는지에 의존한다. 현재 feature 하나만 보고 두 갈래의 미래 상태를 하나로 맞히려고 하면 오차가 생길 수 있다.

~~~mermaid
flowchart LR
 F["Target feature at t"] --> D["Lightweight autoregressive drafter"]
 X["Selected token at t+1"] --> D
 D --> H["Predicted future feature"]
 H --> L["LM head"]
 L --> Y["Next candidate"]
 Y -.-> D
~~~

한 위치 앞선 token 정보를 입력에 포함해 feature 예측의 모호함을 줄이고, target의 LM head로 token 분포를 얻는다. feature를 회귀하는 학습 목적과 token 예측 목적이 결합된다. 정확한 layer 이름·norm의 포함 여부는 대상 구현에서 확인한다.

원전: [EAGLE (2024)](https://arxiv.org/abs/2401.15077). 논문이 보고한 LLaMA2-Chat 70B의 2.7–3.5배 latency speedup은 해당 실험 조건의 결과다.

<br>

## EAGLE-2 (2024-06): 동일한 Tree 크기라도 더 잘 쓸 수 있다

EAGLE-2는 후보 token의 수락 가능성이 위치뿐 아니라 문맥에 따라 달라진다는 관찰에서 시작한다. 고정 tree 대신 draft confidence를 활용해 context-aware tree를 구성한다.

경로의 각 조건부 수락 추정이 c1,c2라면 두 token이 함께 살아남는 확률은 개념적으로 c1×c2다. 가능한 가지가 많을 때 예상 생존 가능성이 낮은 가지까지 무조건 검증하는 대신 유망한 경로에 node 예산을 배치하는 이유다. draft의 confidence는 실제 수락률과 완전히 같은 것은 아니므로 보정이 필요하다.

원전: [EAGLE-2](https://arxiv.org/abs/2406.16858). 저자들은 EAGLE-1 대비 20–40% 빠른 결과를 보고했다. 이 장에서는 tree 선정의 원리를 해설하며 구체적인 pruning 절차는 원문을 따른다.

<br>

## EAGLE-3 (2025-03): 왜 Feature Prediction을 포기했는가

EAGLE은 예측 hidden feature가 target의 실제 feature와 가까워지도록 제약한다. 하지만 SD의 궁극적인 목표는 target의 전체 내부 표현을 재현하는 것이 아니라 검증에서 수락될 token을 제안하는 것이다. feature 회귀를 강제하면 draft가 더 큰 학습 데이터를 사용하더라도 token 예측에 유리한 표현을 자유롭게 만들기 어렵다는 것이 EAGLE-3의 문제의식이다.

EAGLE-3는 직접 token을 예측하고 target의 낮은·중간·높은 layer feature를 융합한다. 단, feature 제약을 없애면 draft 자신의 출력이 실제 target feature와 달라지므로 그 출력을 다음 draft 입력으로 사용할 때 훈련 분포와 추론 분포의 차이가 생긴다.

~~~mermaid
flowchart LR
 L["Low layer"] --> F["Feature fusion"]
 M["Middle layer"] --> F
 H["High layer"] --> F
 F --> D1["Draft step 1"]
 D1 --> D2["Draft step 2"]
 D2 --> D3["Draft step 3"]
 D1 --> CE1["Token loss"]
 D2 --> CE2["Token loss"]
 D3 --> CE3["Token loss"]
~~~

Training-Time Test(훈련 중 추론 모사)는 draft가 자기 예측을 후속 입력으로 사용하는 상황을 훈련에 포함한다. 이 기법은 실제 rollout에서 발생하는 오차 누적에 적응시키고 내부 표현의 자유도를 확보한다. 개념적으로 여러 rollout step의 token cross entropy를 학습할 수 있으나 정확한 mask·loss weight는 논문 §3.2와 구현을 따른다.

원전: [EAGLE-3 v3, 2025-04-23](https://arxiv.org/html/2503.01840v3). 논문은 더 많은 학습 데이터 활용과 acceptance 개선을 보고하며 최대 6.5배 속도 향상, EAGLE-2 대비 약 1.4배, SGLang batch 64에서 1.38배 throughput을 초록에 제시한다. 다른 GPU나 모델의 보장된 개선률이 아니다.

<br>

## 왜 EAGLE-3 이후 병렬화 연구가 등장하는가

EAGLE-3의 draft는 여전히 앞 draft 결과에 의존하여 여러 step을 진행한다. target verification이 병렬이어도 drafter 자체의 직렬 구간은 K 증가와 함께 병목이 될 수 있다. 이를 줄이려는 [P-EAGLE과 DFlash](07-mtp-and-parallel.md)가 후속 연구 축이다.
