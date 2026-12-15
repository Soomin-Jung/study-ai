# 분산 추론: 분할 축과 KV 이동의 비용

[목차](README.md) · [GPU 통신](../hardware/gpu/09-gpu-communication-mental-model.md) · [Inference](../inference/engine-lifecycle.md)

한 GPU에 가중치와 상태가 모두 들어가지 않거나, 지연·처리량 목표를 달성하기 어렵다면 여러 GPU에 일을 배치한다. 분할로 얻는 capacity 또는 병렬 계산의 이득에서 통신·동기화·불균형 비용을 빼야 한다.

| 축 | 분할하는 것 | 주의 |
|---|---|---|
| TP | 같은 layer의 tensor/연산 | all-reduce/all-gather |
| PP | layer 구간 | activation transfer, bubble |
| DP | 요청/batch와 복제본 | weight·state 복제, load balance |
| EP | MoE experts | dispatch/combine 및 imbalance |
| EPLB | expert 배치 및 복제 전략 | 추가 replica memory, migration |
| DCP | decode context/KV 처리 축 | partial attention과 reduction, 그룹 제약 |
| PDD | prefill/decode 단계 | 전송, handoff, 독립 queue |

<br>

## TP의 행렬 유도

Y=XW에서 W를 출력 열 방향으로 p개 분할하면 W=[W1,...,Wp], Yi=XWi. concat(Yi)가 원래 Y다. 입력 행 방향 분할이면 X=[X1,...,Xp], W를 대응 행으로 분할해 Y=sum(XiWi)를 얻는다. 따라서 후자의 결과에는 reduction이 필요하다. 실제 FFN/QKV는 연속 layer 사이에서 shard를 유지해 불필요한 gather를 줄인다.

ring all-reduce에서 메시지 S bytes, p ranks라면 rank당 통신량은 이상적인 ring 모델에서 2(p-1)S/p. 실제 시간은 단계별 latency, link bandwidth, topology, overlap에 좌우된다. [TP와 inference cost](../llm/attention/00b-tp-and-llm-inference-cost-from-first-principles.md).

<br>

## DCP와 online softmax 결합

context를 나눴을 때 rank k가 local scores z_k와 values V_k를 처리한다고 하자. 단순히 local attention output을 평균하면 전체 softmax와 같지 않다. m_k=max z_k, l_k=sum exp(z_k-m_k), u_k=sum exp(z_k-m_k)v_k. 전역 m=max m_k일 때:

~~~math
l=\sum_k e^{m_k-m}l_k,\quad
u=\sum_k e^{m_k-m}u_k,\quad
o=u/l
~~~

local max를 이용한 안정적 결합은 정확한 softmax attention의 수학적 형태다. 실제 DCP의 collective, KV sharding/replication, TP 그룹 제약은 엔진 및 모델별로 검증한다.

<br>

## PDD, transfer, offload

GQA 예시: 48 layers, 8 KV heads, head dim 128, BF16 2 bytes, T=32768. 논리 KV bytes=2×48×8×128×2×32768=6,442,450,944 bytes=6 GiB. ideal effective link bandwidth 50 GB/s에서 전송 하한은 약 129ms. 모든 layer/state가 한 번 이동한다는 가정의 총 논리량이며 rank별 실제 이동량과 동일하지 않다.

NIXL, Mooncake 등 전송 구현은 memory registration, descriptor, transport, completion을 연결한다. 엔진 connector는 request/state의 일관성과 수명을 책임진다. HBM→host 또는 storage offload는 저장 공간을 확보하지만 복원 지연이 추가된다. GPUDirect RDMA는 가능한 data path에서 host staging을 줄일 수 있으며 driver/topology 제약이 있다.

PDD가 유리하려면 interference 완화 및 분리 최적화 효과가 transfer, queue, provisioning 비용보다 커야 한다. request length 분포, KV hit, prefill/decode ratio, transfer latency, SLO goodput으로 검증한다.

원전: [Megatron-LM](https://arxiv.org/abs/1909.08053), [DistServe](https://arxiv.org/abs/2401.09670), [Mooncake](https://arxiv.org/abs/2407.00079), [NIXL](https://github.com/ai-dynamo/nixl).
