# DSpark (2026-07): Semi-Autoregressive Draft와 검증 예산

[목차](README.md) · [DFlash의 한계](07-mtp-and-parallel.md) · [TV와 확률 보존](03-exact-sampling.md) · [기대 수락 길이](04-acceptance-and-cost.md)

원전: *DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation* ([arXiv:2607.05147v1, 2026-07-06](https://arxiv.org/html/2607.05147v1)), §3.1–3.3, §4.3. 공식 구현 안내: [Speculators DSpark](https://docs.vllm.ai/projects/speculators/en/latest/user_guide/algorithms/dspark/).

<br>

## 병렬성과 조건부 예측을 동시에 얻으려는 구조

DSpark는 DFlash 계열의 상대적으로 무거운 병렬 backbone과 가벼운 순차 head를 결합한다. Backbone은 anchor와 mask들을 함께 입력받아 위치별 base logits를 만들고, 가벼운 head가 직전 선택 token에 따라 logits를 수정한다.

~~~mermaid
flowchart TD
 C["Target hidden context + anchor + masks"] --> B["Parallel backbone"]
 B --> U1["Base logits 1"]
 B --> U2["Base logits 2"]
 B --> U3["Base logits 3"]
 U1 --> S1["Sample x1"]
 S1 --> H2["Markov bias"]
 H2 --> S2["Sample x2"]
 U2 --> S2
 S2 --> H3["Markov bias"]
 H3 --> S3["Sample x3"]
 U3 --> S3
 B --> CONF["Confidence head"]
 CONF --> BUD["Verification prefix budget"]
 S1 --> V["Target verification"]
 S2 --> V
 S3 --> V
 BUD --> V
~~~

<br>

## Markov Head를 왜 Low-Rank로 만드는가

이전 token a에 따라 다음 token b의 점수를 수정하는 행렬 B[a,b]를 상상하자. Vocabulary size(어휘 크기)를 V라고 하면 V×V개의 parameter가 필요하다. V=150,000이면 225억 개다. 모든 token pair에 대해 별도 값을 학습하고 저장하기에는 지나치게 크다.

논문의 Eq. 5는 낮은 rank r로 B=W₁W₂를 구성한다. W₁은 [V,r], W₂는 [r,V]이며 직전 token의 embedding만 가져와 bias vector를 계산한다.

~~~math
b_k=W_1[x_{k-1}]W_2,\qquad
q_k=\operatorname{softmax}(u_k+b_k)
~~~

u_k는 backbone의 base logits, b_k는 이전 token에 따른 보정, q_k는 해당 위치의 draft distribution이다. r=256(논문 기본값)이면 parameter 수는 2Vr=76,800,000개로 약 293배 작다. BF16으로 단순 계산하면 약 146.5 MiB(원래 V²은 약 41.9 GiB)이며 metadata·다른 dtype은 제외했다. 계산은 W₁ 전체를 곱하지 않고 이전 token의 row를 lookup한 뒤 r×V projection을 수행한다.

한 위치의 projection FLOPs는 multiply-add를 2로 세면 약 2rV=76.8M이다. batch와 K, sampling, memory traffic까지 포함하면 작은 head도 비용이 0은 아니다. low-rank factorization이 기존 행렬을 실제로 SVD 분해해 얻은 것이라는 의미는 아니다. 저랭크 구조를 학습한다.

<br>

## RNN Head는 무엇을 추가하는가

Recurrent Neural Network(순환 신경망, RNN) head 변형은 직전 token만 보는 Markov 방식에서 더 나아가 block 내부 prefix를 recurrent state로 요약한다. 논문은 이전 state, 이전 token embedding, 현재 backbone hidden을 결합한 gated update를 설명한다. 더 긴 의존성을 반영할 수 있지만 순차 연산과 구현 비용이 늘어난다. 저자들은 긴 proposal에서 일부 추가 개선을 보고하면서 default로 Markov head를 선택했다.

<br>

## Confidence Head와 TV

표준 speculative rejection sampling의 한 위치 기대 수락률은 1-TV(p,q)다. 논문 Eq. 8의 confidence 목표는 다음이다.

~~~math
c_k^*=1-\frac12\|q_k-p_k\|_1
~~~

p_k는 target의 조건부 분포, q_k는 draft의 조건부 분포다. || ||₁은 각 vocabulary 성분의 절댓값 차이를 더한 값이다. confidence head는 target forward 없이도 후보의 수락 가능성을 추정하는 데 활용할 수 있도록 학습한다. 이는 실제 수락 여부를 미리 확정하는 값이 아니다.

앞 위치부터 통과해야 하므로 조건부 confidence를 곱해 prefix의 생존 가능성을 추정한다. 낮은 confidence suffix를 굳이 검증하지 않을 수 있지만, 어떤 길이가 좋은지는 batch size와 GPU 검증 비용에도 의존한다. Adaptive Verification(적응형 검증)은 proposer 구조와 구분되는 실행 정책이다.

<br>

## 학습 목적과 논문의 실험

논문은 draft와 target의 분포 차이 및 confidence 예측을 학습에 사용한다. [NVIDIA Megatron Bridge의 DSpark 학습 설계](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/dspark-speculative-decoding.html)는 raw L1 학습 항과 confidence label의 1/2 계수를 구분한다.

논문 §4.3.2의 특정 실험에서 제안 길이 7일 때 DFlash보다 accepted length가 math/code/chat에서 각각 16/15/18% 증가했고 길이 15에서는 30/26/22% 증가했다. batch 128의 해당 latency 비교에서 순차 head의 추가 비용은 상대적으로 작았다. 이 수치는 논문의 target·depth·workload와 비교 기준에 종속된다.

DeepSeek-V4처럼 native DSpark가 함께 배포되는 사례와 다른 모델의 별도 trained drafter를 구분한다. 모델별 checkpoint, anchor slot 관례, spec config는 [vLLM token budget](02-vllm-token-budget-and-slot-topology.md)과 [DeepSeek-V4 사례](../../models/deepseek-v4/05-mtp-dspark-and-speculative-decoding.md)를 참조한다.
