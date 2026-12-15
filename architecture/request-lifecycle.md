# 요청 수명주기, 사용량 및 SLO

[목차](README.md) · [Inference](../inference/README.md)

각 요청은 식별자와 deadline을 받고 인증, 정책 판정, admission, routing, engine queue, forward, streaming, 종료를 거친다. 같은 request id를 전체 경로에서 추적하되 사용자 데이터 원문을 무조건 기록하지 않는다.

직렬 경로에서 TTFT≈gateway+auth+policy+route+queue+prefill+first-token transport. agent loop, cache, 중첩 연산은 별도 모델링하며 단계가 병렬이면 단순 합산하지 않는다. E2E p95는 단계별 p95의 합이 아니다. 개별 trace 또는 적절한 joint distribution이 필요하다. ITL은 연속 토큰 간격, TPOT는 흔히 첫 토큰 이후 평균 token 시간이며 측정 정의를 명시한다.

Little's law L=λW는 안정적인 시스템의 장기 평균 관계다. 100 requests/s, 평균 체류 2s라면 평균 동시 요청 약 200개다. 이는 p95나 한 순간의 queue depth를 예측하는 식이 아니다.

<br>

## 사용량 및 비용

예약과 실제 사용량을 분리한다. admission에서 제한량을 원자적으로 예약하고 종료 시 실제 usage로 정산한다. 중단 요청의 처리된 토큰, cache hit token, provider-side tool call, 재시도 중복 과금을 계약에 맞게 기록한다. ledger의 idempotency key와 append-only 이벤트, reconciliation이 중요하다.

~~~math
C=\sum_k n_k r_k / U_k + C_{\mathrm{tool}}
~~~

n_k는 token category별 수량, r_k는 단위 가격, U_k는 가격표의 token 단위(예: 10^6). 실제 원가(GPU 시간, 전력, 네트워크)와 사용자 청구 가격은 별도다. cache hit discount와 compute saving은 동일하지 않을 수 있다.

지표: TTFT, ITL, E2E, queue wait, input/output throughput, goodput under SLO, error/abort, cache hit, tenant quota, cost. request ID는 trace/log에, 무한 cardinality를 만드는 사용자 식별자는 일반 metric label에서 피한다.
