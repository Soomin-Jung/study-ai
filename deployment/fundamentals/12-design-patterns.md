# 모델별 배포 설계와 설정의 상호작용

[개론](README.md) · [모델별 운영 패턴](../optimization/06-model-architecture-playbook.md)

<br>

## 모델을 먼저 분류한다

| 구조 | 확인할 물리량 | 후보 최적화 |
|---|---|---|
| Dense GQA | 전체 weight, KV head, context 길이 | TP/DP, dtype, KV cache, SD |
| MoE | 전체/활성 weight, top-k, expert skew | EP/EPLB, 통신 backend, quantization |
| MLA | latent cache layout, TP 복제량 | DCP, MLA backend, KV dtype |
| Long-context dense | attention pair 비용, KV read/write | PCP/DCP, chunking, PDD |
| Hybrid recurrent | layer별 KV/state, recurrent precision | cache group, state dtype, kernel 지원 |
| VLM (Vision-Language Model, 시각언어 모델) | encoder/pixel/token budget, multimodal cache | encoder batching, 별도 cache, preprocessing |
| Pooling/embedding/reranking | sequence/pair forward, 출력 shape | batch token budget, length bucketing, padding |

Pooler 계열은 일반적으로 autoregressive decode의 ITL이나 SD를 적용하는 대상이 아니다. 입력 처리량, pair throughput, latency, 검색 품질을 본다. VLM도 image count만 아니라 실제 visual token, encoder activation, context 상태를 봐야 한다.

<br>

## 설정은 서로 영향을 준다

~~~mermaid
flowchart TD
 Q["Weight quantization"] --> W["Less weight memory (if supported)"]
 W --> K["Potentially larger KV pool"]
 C["KV dtype"] --> K
 C --> T["Transfer and attention read bytes"]
 K --> N["More admissible sequences"]
 N --> M["Larger actual batch"]
 M --> G["GEMM / expert work and graph shapes"]
 D["DCP"] --> K
 D --> L["Partial output communication"]
 E["EPLB replicas"] --> W2["Extra weight memory"]
 W2 --> K2["Less room for KV"]
 E --> S["Less rank skew (if successful)"]
~~~

화살표는 가능한 원인 관계이지 항상 발생하는 결과가 아니다. 예를 들어 cache pool이 커져도 arrival rate가 낮거나 MNS가 먼저 제한하면 batch는 커지지 않는다. EP 통신이 병목이라면 weight 양자화의 이득이 기대보다 작을 수 있다.

<br>

## 단계별 설계 절차

모델 config에서 layer, expert, active parameter, attention head/state를 확인한다. weight와 KV/state, graph 및 통신 buffer를 rank별로 예산화한다. 실제 GPU topology에서 배치 후보를 만들고 backend가 지원하는 dtype 및 group 조건을 확인한다. 그 뒤 MBT/MNS와 scheduling을 workload에 맞춰 조절하고, SLO와 비용을 비교한다. PDD·SD·EPLB처럼 추가 복잡성이 있는 기능은 baseline에서 확인한 병목을 해결할 때 도입한다.

실험 결과가 달라지는 이유를 찾기 위해 resolved config, startup memory, 실제 selected backend, rank별 telemetry, workload와 output 품질을 함께 남긴다. 옵션 이름이나 공개 논문 최고 성능만으로 운영값을 선택하지 않는다.

[Pooling](../../pooling/README.md) · [VLM](../../vlm/README.md) · [Attention](../../llm/attention/README.md) · [모델별 사례](../../models/README.md).
