# PDD, KV 이동과 cache 계층

[개론](README.md) · [KV transfer 심화](../kv-transfer-and-offload.md) · [P/D 최적화](../optimization/04-prefill-decode-optimization.md)

<br>

## 같은 GPU에서 처리해야만 하는가

Prefill-Decode Disaggregation(프리필·디코드 분리, PDD)은 prompt 처리와 생성의 실행 자원을 분리한다. 서로 다른 batch 크기, 병렬화와 scheduling 전략을 선택할 수 있지만 KV state 호환성과 전송 계약을 충족해야 한다.

~~~mermaid
flowchart LR
 R["Router"] --> P["Prefill queue and GPUs"]
 P --> K["KV connector / transport"]
 K --> D["Decode queue and GPUs"]
 D --> C["Client stream"]
 D <--> H["Host cache"]
 H <--> S["Storage or remote cache"]
~~~

NIXL(NVIDIA Inference Transfer Library, 추론 전송 라이브러리)은 전송 추상화와 구현에 관계하며 Mooncake는 KV 중심 서빙 architecture와 구현을 제안한다. 엔진 connector는 request state, cache block 전달, 완료 및 수명 관리를 연결한다. 라이브러리 이름만으로 RDMA(Remote Direct Memory Access, 원격 직접 메모리 접근)를 실제 사용하는지 단정할 수 없다.

<br>

## 전송 비용과 단계별 수용률

6 GiB KV state를 50 GB/s의 유효 bandwidth로 전달하는 이상 하한은 6×2^30/(50×10^9)≈129ms다. FP8 raw payload가 절반이라면 약 64ms다. scale, shard duplication, registration, queue, handshake, completion, layout 변환은 별도다.

가상의 P pool이 초당 새 prompt 100,000 tokens, D pool이 초당 output 5,000 tokens를 처리하고 평균 요청당 새 input 20,000, output 1,000 token이라면 단계별 상한은 모두 5 req/s다. transfer가 평균 4 GiB/request이고 aggregate effective bandwidth가 10 GB/s라면 transfer 상한은 약 2.33 req/s다. 입력/출력 길이 분포, 동시성, burst, hit ratio, SLO를 제외한 단순 모델이며 실제 capacity는 더 낮을 수 있다.

<br>

## Cache 재사용과 offload는 다르다

| 방식 | 절약 대상 | 추가 비용 |
|---|---|---|
| Prefix caching (접두사 캐싱) | 반복 prompt 계산 | residency, eviction |
| KV offload (키-값 상태 오프로딩) | GPU memory capacity | host/storage 이동 |
| KV-aware routing | 재사용할 replica 탐색 | metadata, queue imbalance |
| PDD | phase 간 간섭 및 배치 제약 | handoff, 독립 queue |
| Context compression | 저장·조회 상태량 | 정보 손실/압축 계산 |

Prefix hit는 token 기준인지 요청 기준인지, local인지 external인지 명시한다. cache affinity를 강하게 유지하면 일부 replica의 queue가 길어질 수 있다. 재계산 비용과 restore 비용을 각각 비교한다.

원전: [DistServe](https://arxiv.org/abs/2401.09670), [Splitwise](https://arxiv.org/abs/2311.18677), [Mooncake](https://arxiv.org/abs/2407.00079), [SGLang](https://arxiv.org/abs/2312.07104). [NIXL](https://github.com/ai-dynamo/nixl).
