# Scheduler: 요청 수와 토큰 수를 구분하기

[개론](README.md) · [Scheduler 심화](../optimization/01-scheduler-token-budget.md) · [SD slot topology](../../inference/speculative-decoding/02-vllm-token-budget-and-slot-topology.md)

<br>

## 왜 iteration마다 batch를 다시 만드는가

Continuous Batching(연속 배치)은 전체 요청이 끝날 때까지 고정 batch를 유지하지 않고 iteration마다 완료 요청을 빼고 새 요청을 넣는 방식이다. 요청 길이가 서로 달라도 GPU를 효율적으로 공유할 수 있다. KV capacity와 admission control(입장 제어)이 뒷받침되어야 한다.

~~~mermaid
flowchart LR
 W["Waiting queue"] --> S["Scheduler: admission and budget"]
 R["Running sequences"] --> S
 K["Available KV blocks"] --> S
 S --> B["Scheduled token positions"]
 B --> M["Model runner"]
 M --> R
 M --> F["Completed / aborted"]
~~~

<br>

## MBT, MNS와 실제 계산 token

| 설정 | 의미 |
|---|---|
| max_model_len | 허용 sequence 길이 |
| max_num_batched_tokens (MBT, 최대 배치 토큰 수) | iteration의 token/slot envelope |
| max_num_scheduled_tokens | scheduler가 직접 배정할 token 예산 |
| max_num_seqs (MNS, 최대 시퀀스 수) | iteration sequence 상한 및 runner 크기 관련 |
| gpu_memory_utilization | 인스턴스 메모리 예산 |
| max_num_active_seqs | 최신 문서의 별도 RUNNING admission 제한 |

max_num_active_seqs는 2026-12-16 latest 문서의 옵션으로 이전 버전 지원을 가정하지 않는다. 같은 문서의 max_num_inflight_kv_loads 및 max_async_kv_loads_per_step은 async KV load의 보유 수와 시작량을 제한한다.

MBT=8192이고 SD 없이 100개 decode query가 하나씩 먼저 배정되는 가상 iteration에서는 8092 slot을 prefill에 배정할 여지가 있다. 실제 priority, partial prefill, KV block, sequence 수, encoder, SD headroom, backend alignment에 따라 달라진다. MBT는 초당 token 수도, 전체 context 길이도 아니다.

<br>

## Chunked prefill은 무엇을 바꾸는가

긴 prompt를 한 iteration에 모두 처리하면 이미 생성 중인 요청이 기다릴 수 있다. Chunked Prefill(분할 프리필)은 prompt를 여러 iteration으로 나누고 decode와 함께 배치할 수 있게 한다.

![개념적인 prefill과 decode 실행 순서](assets/scheduling.svg)

작은 chunk는 decode interruption을 줄일 수 있으나 prefill 효율과 진행 속도에 손해가 생길 수 있다. 큰 MBT는 큰 GEMM의 이점을 제공할 수 있지만 iteration 시간이 길어져 ITL tail이 커질 수 있다. 이는 가설이지 모든 workload의 단조 관계가 아니다.

<br>

## 실제 work와 예산의 차이

각 iteration의 runnable token, token budget, sequence 제한, 사용 가능한 KV, backend 제약이 함께 work를 정한다. KV에 여유가 없어 preemption(선점 후 재스케줄)이 발생하면 이미 수행했던 prefill을 다시 계산하는 비용이 발생할 수 있다. 더 큰 MBT가 반드시 더 큰 batch로 이어지는 것은 아니다.

Speculative Decoding(추측적 디코딩, SD)은 draft input slot, target verification position, accepted token, KV lookahead를 서로 다르게 만든다. 동일 K라도 EAGLE, DFlash, DSpark, MTP의 slot topology가 다르다. 버전마다 회계 방식이 바뀌므로 [SD 전용 심화 교재](../../inference/speculative-decoding/02-vllm-token-budget-and-slot-topology.md)를 확인한다.

원전: [Orca](https://www.usenix.org/conference/osdi22/presentation/yu), [Sarathi-Serve](https://arxiv.org/abs/2403.02310). 구현: [vLLM optimization](https://docs.vllm.ai/en/latest/configuration/optimization/), [engine arguments](https://docs.vllm.ai/en/latest/configuration/engine_args/).
