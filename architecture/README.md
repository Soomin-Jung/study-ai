# AI Platform Architecture — 서비스 제공자의 관점

[홈](../README.md) · [Inference](../inference/README.md) · [Deployment](../deployment/README.md) · [Guardrails](../guardrails/README.md)

서비스 제공자는 모델 호출을 처리하는 전체 경로의 계약, 실패 처리, 상태, 관측 가능성을 설계한다. 엔진 단독 성능이 서비스 SLO를 보장하지 않는다.

~~~mermaid
flowchart LR
 C[Client] --> G[API gateway]
 G --> A[Auth and quota]
 A --> P[Policy]
 P --> R[Router]
 R --> X[Response cache]
 X -->|Miss| O[Agent orchestration or inference]
 O --> E[Engine endpoints]
 E --> O
 O --> S[Response stream]
 X -->|Hit| S
 S --> C
 S --> U[Usage ledger]
 A --> U
 R --> M[Telemetry]
 E --> M
 U --> M
 K[Control plane] --> R
 K --> E
~~~

이것은 논리적 구성 예시다. 실제 순서, cache 위치, agent 실행 경로는 보안·계약에 따라 달라진다.

| 경계 | 책임 | 실패·검증 |
|---|---|---|
| Gateway | TLS, protocol, admission | 429, timeout, body limit |
| Auth/quota | identity, 권한, RPM/TPM/budget | 원자적 reservation, 중복 요청 |
| Policy | input/output/tool 검사 | fail-open/closed, audit |
| Router | model/replica 선택, locality, load | stale health, retries, skew |
| Orchestration | tool loop, state, cancellation | 멱등성, deadline, 권한 |
| Engine | batching, KV/cache, sampling | queue, OOM, abort |
| Response cache | 동일 계약 내 재사용 | tenant isolation, version, sampling, invalidation |
| Ledger | 토큰 사용량, 가격표, charge | streaming 종료·실패·재시도 reconciliation |
| Telemetry | latency, throughput, error, tracing | cardinality, sampling, clock |
| Control plane | desired state, rollout, drain | convergence, rollback |

[요청 수명주기와 계정](request-lifecycle.md) · [라우팅·캐시](routing-cache.md). 이론적 아키텍처와 특정 운영 구성은 구분한다.

<br>

## 네트워크와 서비스 경계

- [Networking 교재](networking/README.md)
- [HTTP와 streaming](networking/01-http-request-response-and-streaming.md)
- [SSE](networking/02-sse-deep-dive.md) · [WebSocket](networking/03-websocket-deep-dive.md)
- [Kubernetes Service와 endpoints](networking/10-kubernetes-service-endpoints.md)
- [L4/L7 요청 라우팅](networking/11-l4-l7-llm-serving-routing.md)

<br>

[Agentic 요청 오케스트레이션](orchestration.md)
