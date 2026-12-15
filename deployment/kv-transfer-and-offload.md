# KV cache 전송과 offloading

[배포 목차](README.md) · [분산 추론의 수학](parallelism-and-kv.md) · [GPU 메모리 계층](../hardware/cuda/03-memory-hierarchy.md)

<br>

## 같은 KV를 재사용하되 위치와 수명은 다르다

Prefill-Decode Disaggregation(프리필·디코드 분리, PDD)은 prefill에서 만든 상태를 다른 실행 자원에서 이어서 decode하는 배치 방식이다. Offloading(오프로딩)은 상태를 더 큰 또는 저렴한 메모리 계층으로 이동했다가 필요할 때 가져오는 방식이다. Prefix caching(접두사 캐싱)은 같은 prefix의 계산을 재사용한다.

~~~mermaid
flowchart LR
 P["Prefill GPU: KV blocks"] --> N["Transfer layer"]
 N --> D["Decode GPU: local KV"]
 D --> H["Host memory / storage tier"]
 H --> D
 R["Router: placement and metadata"] -.-> P
 R -.-> D
~~~

NIXL(NVIDIA Inference Transfer Library)은 전송 추상화와 데이터 이동에 관련된 라이브러리이고 vLLM connector는 엔진의 상태 관리와 전송 계약을 연결한다. Mooncake는 KV 중심 분리형 서빙을 제안한 시스템 및 구현 생태계다. 명칭만으로 동일한 기능을 보장하지 않는다.

<br>

## 이동할 데이터량

Full attention에서 K와 V를 저장하고 layer 수 L, token 수 T, KV head 수 H, head dimension d, element 크기 s bytes라면 논리적 KV 용량은 2LTHds bytes다. GQA와 MQA는 H를 줄인다. MLA 및 recurrent state는 저장 형식이 달라 이 식을 그대로 적용하면 안 된다.

~~~math
t_{\mathrm{transfer}}\ge \frac{B_{\mathrm{moved}}}{W_{\mathrm{effective}}}
~~~

실제 전송 시간은 registration, handshake, metadata, contention, queueing, layout conversion 등 추가 비용을 갖는다. GPU별로 데이터를 나눠 병렬 전송할 수 있으나 총 논리량과 rank당 bytes, 물리 link의 aggregation bandwidth를 구분한다.

<br>

## 상태 계약

요청 ID, layer와 block 위치, dtype, shape, position, cache version, transfer completion을 일치시킨다. Decode가 준비되지 않은 상태를 읽지 않도록 완료 조건을 관리하고, 요청 취소·실패 시 양쪽의 block과 참조를 해제한다. KV cache를 공유할 때 tenant와 모델 revision, adapter, template 및 prefix 동일성도 고려한다.

원전: [Mooncake (2024)](https://arxiv.org/abs/2407.00079), [DistServe](https://arxiv.org/abs/2401.09670), [NIXL](https://github.com/ai-dynamo/nixl), [vLLM engine arguments](https://docs.vllm.ai/en/latest/configuration/engine_args/). 버전별 동작과 실제 운영 검증은 운영 기록에 분리한다.
