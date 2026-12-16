# 분산 배포의 축과 GPU 수

[개론](README.md) · [분산 추론의 수학](../parallelism-and-kv.md) · [NCCL](../../hardware/gpu/13-nccl-collectives-observability-labs.md)

<br>

## 무엇을 분할하고 복제하는가

| 방식 | 분할 대상 | 비용 |
|---|---|---|
| Tensor Parallelism (텐서 병렬화, TP) | layer tensor/연산 | all-reduce, all-gather |
| Pipeline Parallelism (파이프라인 병렬화, PP) | layer 구간 | activation 이동, bubble |
| Data Parallelism (데이터 병렬화, DP) | 요청·batch | replica/group별 상태 |
| Expert Parallelism (전문가 병렬화, EP) | MoE 전문가 | dispatch/combine |
| Prefill Context Parallelism (프리필 문맥 병렬화, PCP) | prefill 시퀀스 계산 | context 교환 |
| Decode Context Parallelism (디코드 문맥 병렬화, DCP) | decode KV와 context 조회 | partial output/LSE 결합 |

PDD는 실행 단계 분리, EPLB는 expert placement 정책이다. 독립적인 world-size multiplier로 계산하지 않는다.

~~~mermaid
flowchart TD
 A["Model partition"] --> TP["TP: split tensor"]
 A --> PP["PP: split layers"]
 A --> EP["EP: split experts"]
 B["Work / context partition"] --> DP["DP: split requests"]
 B --> PCP["PCP: split prefill work"]
 B --> DCP["DCP: split decode KV context"]
 C["Placement policy"] --> LB["EPLB: remap experts"]
 C --> PD["PDD: separate phases"]
~~~

<br>

## TP와 DCP

KV head가 적은 모델에서는 TP를 늘려도 KV가 복제될 수 있다. DCP는 context 위치를 여러 rank에 나누어 저장·조회하고 결과를 합친다.

~~~mermaid
flowchart LR
 Q["One decode query"] --> A["Rank A: KV context part 1"]
 Q --> B["Rank B: KV context part 2"]
 A --> C["Partial output + LSE"]
 B --> C
 C --> O["Combined attention result"]
~~~

부분 softmax output을 단순 평균하면 정확하지 않다. local max와 지수합 또는 LSE(Log-Sum-Exp, 로그 지수합)를 사용해 합친다. [수식 유도](../parallelism-and-kv.md).

가상 MLA layout에서 TP4가 각 rank에 같은 KV를 복제하고 DCP4로 context를 균등 분할한다면 rank당 상태는 이상적으로 1/4이다. 실제 layout과 group 조건은 구현에 의존한다.

<br>

## GPU 수를 계산할 때 DCP를 곱하지 않는다

2026-12-16 공식 vLLM 문서는 DCP가 world size를 늘리지 않으며 PCP 없이 TP rank를 재사용한다고 설명한다. PCP는 world size를 늘리지만 그 자체가 KV shard 수를 늘리는 설정은 아니다. TP4×PP2×DP2×PCP1의 단순 예는 16 GPU process다. DCP2가 그 자체로 32 GPU를 뜻하지 않는다. EP는 MoE group에서 TP·DP·PCP rank를 활용할 수 있다. 엔진의 resolved group 및 divisibility가 우선한다.

<br>

## 통신과 병렬화의 손익

ring all-reduce에서 이상적 rank당 traffic은 2(p-1)S/p다. 실제 시간은 메시지 크기, 통신 단계 latency, bandwidth, topology, synchronization에 좌우된다. PP에서는 stage 불균형과 bubble을 확인한다. NVLink/NVSwitch, InfiniBand/RoCE 및 실제 NCCL data path가 중요하다.

공식: [vLLM context parallel](https://docs.vllm.ai/en/stable/serving/context_parallel_deployment/), [engine arguments](https://docs.vllm.ai/en/latest/configuration/engine_args/). 원전: [Megatron-LM](https://arxiv.org/abs/1909.08053). [심화](../optimization/05-parallelism-and-fabric.md).
