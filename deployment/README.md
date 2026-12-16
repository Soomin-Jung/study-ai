# Deployment & optimization

[홈](../README.md) · [Inference](../inference/README.md) · [Hardware](../hardware/README.md) · [Architecture](../architecture/README.md)

<br>

## 배포 최적화 개론

[모델부터 GPU, Scheduler, 메트릭까지 이어지는 통합 개론](fundamentals/README.md) — 13개 장으로 구성한 입문·설계 교재. 기존 세부 교재는 심화 경로로 연결한다.

<br>

최적화의 목적은 단순 GPU utilization 최대화가 아니라 정해진 SLO, 비용, capacity, 안정성 아래 goodput을 높이는 것이다.

| 기법 | 분할/변환 대상 | 대표 trade-off |
|---|---|---|
| TP | layer tensor 연산·weight | collective와 topology |
| PP | layer 구간 | pipeline bubble, activation transfer |
| DP | replica 또는 batch | weight 복제, routing |
| EP | MoE experts | token dispatch, all-to-all, imbalance |
| EPLB | expert load distribution | placement·replication 비용 |
| DCP | decode의 context/KV 축 | context communication, 구현 조건 |
| PDD | prefill/decode 실행 자원 | KV transfer·queue·resource ratio |
| Offloading | GPU 밖의 weight/KV/state | bandwidth·latency·reuse |
| Quantization | 수치 표현 | 오차·kernel 지원·bandwidth |
| Speculative decoding | draft와 target verification | acceptance·추가 계산·메모리 |

PDD는 prefill의 compute-heavy 작업과 decode의 bandwidth-sensitive 작업을 독립 튜닝할 수 있지만 두 단계의 병목이 다르다는 가설이 전제다. prompt 길이 T에서 KV bytes B_KV를 이동한다면 전달 시간의 이상 하한은 B_KV / effective bandwidth. 실제는 registration, scheduling, contention, topology 및 metadata 비용이 추가된다. NIXL은 데이터 전송 추상화/라이브러리이고 특정 엔진의 connector와 동일 개념이 아니다.

실험은 workload 분포, model revision, dtype, GPU topology, token budget, concurrency를 고정하고 바꾼 변수만 기록한다. TTFT·ITL·E2E·SLO goodput·통신·HBM·전력과 오류를 측정한다.

<br>

## 심화 교재

- [Serving optimization](optimization/README.md)
- [Prefill/Decode 최적화](optimization/04-prefill-decode-optimization.md)
- [Parallelism과 fabric](optimization/05-parallelism-and-fabric.md)
- [분산 축과 KV 이동의 계산](parallelism-and-kv.md)
- [실험 설계](optimization/07-observability-and-experiment-design.md)

<br>

[KV 전송과 offloading](kv-transfer-and-offload.md)
