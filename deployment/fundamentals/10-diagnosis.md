# 메트릭으로 병목의 인과관계를 좁히는 법

[개론](README.md) · [메트릭](09-metrics.md) · [GPU 병목 진단](../../hardware/gpu/07-llm-serving-bottleneck-diagnosis.md)

<br>

## 먼저 latency의 위치를 찾는다

클라이언트의 TTFT가 늘어도 engine TTFT가 정상이라면 gateway, proxy, tokenizer, network, client streaming 등의 시간이 원인일 수 있다. engine queue와 prefill phase가 늘었는지를 분리한 후 GPU 지표를 본다.

~~~mermaid
flowchart TD
 A["Client latency worsens"] --> B{"Engine latency also worsens?"}
 B -->|No| C["Proxy, network, client, admission path"]
 B -->|Yes| D{"Queue or execution?"}
 D -->|Queue| E["Capacity, admission, KV, routing"]
 D -->|Execution| F{"Prefill or decode?"}
 F -->|Prefill| G["Compute, long context, chunking"]
 F -->|Decode| H["HBM, KV, collective, launch, SD"]
 E --> I["Controlled comparison"]
 G --> I
 H --> I
 C --> I
~~~

<br>

## 관찰은 가설을 만든다

| 관찰 | 가능한 원인 | 확인 방법 |
|---|---|---|
| TTFT↑, queue↑, prefill 시간 안정 | admission/capacity | KV usage, waiting reason, arrival rate |
| ITL tail↑, 큰 prompt 동시 유입 | mixed batch 간섭 | prefill-only/decode-only와 비교 |
| output tok/s 정체, running↑ | saturation | offered load sweep, goodput |
| KV 사용률↑, preemption↑ | state capacity | context bucket, actual block usage |
| Tensor Active 낮고 DRAM Active 높음 | memory bound 후보 | 실제 HBM bytes/s, kernel roofline |
| GPU idle gap, CPU thread busy | launch/CPU bottleneck 후보 | Nsight Systems trace, event loop |
| rank별 latency 편차, all-to-all 대기 | EP imbalance/fabric 후보 | expert load, NCCL trace |
| D pool queue↑, transfer pending↑ | KV 전달/입장 문제 | transfer time, failure, expiry, D admission |
| SD accepted length↑, tok/s↓ | verify/extra slot 비용 | draft/verify duration, batch, graph memory |

하나의 지표 조합만으로 원인을 확정하지 않는다. GPU Util이 높아도 tensor 연산률이 낮을 수 있다. DRAM Active가 높다고 물리 대역폭 peak에 도달했다는 뜻은 아니다. preemption은 메모리 용량과 스케줄링 정책의 결과일 수 있다.

<br>

## 통신의 병목은 평균을 가린다

TP/EP group은 동기화 경계에서 늦은 rank를 기다릴 수 있다. 평균 SM activity가 높아도 특정 rank가 collective에서 지연되면 전체 step이 길어진다. rank별 max/min, skew, topology, message size, collective duration을 확인한다. NCCL(NVIDIA Collective Communications Library, 집단 통신 라이브러리)과 DCGM의 계측 경계는 다르다.

<br>

## 비교 실험으로 원인을 좁힌다

동일 checkpoint, 동일 입력 길이·출력 제한, cache warm/cold, 동일 부하를 유지한 상태에서 하나의 제약만 바꾼다. 예를 들어 MBT 변경 전후에는 scheduled work, iteration latency, TTFT/ITL, queue, KV 및 실제 graph 실행 경로를 함께 비교한다. 개선 효과가 특정 부하에서만 나타나면 해당 범위를 기록한다.

[관측과 실험 심화](../optimization/07-observability-and-experiment-design.md) · [운영 튜닝](../optimization/08-production-tuning-runbook.md).

호스트 원인에 대한 별도 관측: [시스템 메트릭과 병목](../../systems/09-observability.md) · [CPU/GPU/NIC 배치](../../systems/10-serving-placement.md).

[물리 통신 병목의 계측](../../hardware/interconnect/07-measurement.md) · [경로별 비용 계산](../../hardware/interconnect/08-path-budget.md).
