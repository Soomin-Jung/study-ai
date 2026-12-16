# EP와 EPLB: 전문가 혼합 모델의 부하 균형

[개론](README.md) · [분산 배포](04-parallelism.md)

<br>

## 실제로 GPU 사이를 이동하는 것

MoE router는 token마다 일부 논리 expert를 선택한다. EP에서는 해당 expert가 있는 rank로 activation을 보내고 결과를 받아 가중합한다.

~~~mermaid
flowchart LR
 T["Tokens"] --> R["Router: logical top-k"]
 R --> D["Dispatch activations"]
 D --> E0["Rank 0 experts"]
 D --> E1["Rank 1 experts"]
 D --> E2["Rank 2 experts"]
 E0 --> C["Combine weighted results"]
 E1 --> C
 E2 --> C
 C --> O["Next layer"]
~~~

N tokens, top-k=k, hidden d, activation b bytes에서 모든 route가 remote이고 입력/출력이 같은 크기라면 단순 logical payload는 약 2Nkdb bytes다. local route, padding, packed dispatch, quantized communication, shared expert와 collective overhead를 별도로 고려한다.

<br>

## 가장 느린 rank를 기다리는 문제

rank별 token-expert pair 수 n_i의 불균형은 max(n_i)/mean(n_i)로 설명할 수 있다. 동일 compute 성능과 선형 작업 비용을 가정한 간단한 모델이다.

![불균등한 가상 부하](assets/expert-before.svg)

[120,40,20,20]이면 평균 50, ratio 2.4다. 같은 200개를 [55,50,45,50]으로 배치한다면 ratio 1.1이다.

![균형을 조절한 가상 부하](assets/expert-after.svg)

실제 개선률이 120/55라는 뜻은 아니다. 통신, GEMM shape, 동기화 비용이 달라진다.

<br>

## EPLB와 추가 메모리

Expert Parallel Load Balancing(전문가 병렬 부하 균형, EPLB)은 논리 expert 선택을 유지하면서 물리 expert 배치·replica mapping을 조절한다. 학습 단계의 auxiliary balancing loss와 다르다.

E experts, R 추가 replicas, P EP ranks에서 균등 분배하면 rank당 (E+R)/P slots다. expert 하나의 weight W_e bytes, L개 동일 MoE layer라면 전체 추가 payload LRW_e, rank당 균등 추가량 LRW_e/P다. 통신 staging buffer 및 다른 expert 크기는 제외했다.

window_size는 부하 통계 범위, step_interval은 재균형 주기, num_redundant_experts는 추가 replica 수다. 2026-12-16 공식 문서는 대표 workload 기반 정적 initial placement 및 runtime rebalance도 설명한다. 정확한 단위와 validation은 버전을 확인한다.

EPLB 적용 전후에는 expert token histogram, rank step skew, dispatch/combine duration, collective traffic, KV capacity와 tail latency를 함께 확인한다. 평균 GPU utilization만으로 판단할 수 없다.

원전: [Switch Transformers](https://arxiv.org/abs/2101.03961), [DeepSeek-V3](https://arxiv.org/abs/2412.19437). 구현: [vLLM EP/EPLB](https://docs.vllm.ai/en/latest/serving/expert_parallel_deployment/), [DeepSeek EPLB](https://github.com/deepseek-ai/EPLB).
