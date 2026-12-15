# 요청 라우팅과 캐시 계층

[목차](README.md) · [Deployment](../deployment/README.md)

L4 balancing은 연결 수준, L7 routing은 요청의 model, deadline, 길이, queue 및 locality를 고려할 수 있다. Round-robin은 균일 작업 가정에서 간단하나 prefill 길이가 크게 다르면 포드별 workload가 불균형할 수 있다. active requests만 세면 1K와 100K 입력을 동일 작업으로 취급한다. queue token estimate, estimated service time, prefix affinity, topology, health를 함께 비교한다. 최적 정책은 workload와 overhead에 따라 다르다.

캐시는 세 층으로 나뉜다.

| 캐시 | 저장 대상 | 재사용 효과 |
|---|---|---|
| Response cache | 최종 응답과 계약 metadata | 모델 호출을 생략할 수 있음 |
| Prefix KV | 동일 prefix의 중간 상태 | prefill 계산 일부 절감 |
| External/offloaded KV | GPU 밖 또는 다른 엔진의 상태 | HBM 부담 완화 또는 이동·재사용 |

Response cache의 key에는 tenant/권한, model revision, template, sampling, tool schema, retrieval context 등 결과에 영향을 주는 요소가 포함되어야 한다. stochastic 요청의 동일 응답 재사용은 API 계약과 맞아야 한다. cache는 권한 검사를 우회해서는 안 된다. KV cache key, layout, dtype 및 position/RoPE 조건은 엔진 내부 정합성 문제다.

Retry는 오류를 복구할 수 있지만 overload를 악화시키거나 tool의 부작용을 중복시킬 수 있다. deadline, budget, backoff, circuit breaker, idempotency, 이미 시작된 stream의 처리 정책을 명시한다.
