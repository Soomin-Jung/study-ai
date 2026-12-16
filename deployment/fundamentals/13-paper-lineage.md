# 배포 최적화의 기술 계보와 원전 지도

[개론](README.md) · [논문 리뷰](../../papers/README.md)

<br>

## 각 연구가 해결한 문제

~~~mermaid
flowchart TD
 A["Megatron-LM: tensor partition"] --> D["Distributed placement"]
 B["Orca: iteration scheduling"] --> C["PagedAttention: KV blocks"]
 C --> E["Sarathi-Serve: chunked prefill"]
 C --> F["DistServe / Splitwise: phase separation"]
 C --> G["Mooncake / SGLang: cache and routing"]
 H["FlashAttention: IO-aware attention"] --> I["GPU execution"]
 J["GPTQ / AWQ / SmoothQuant"] --> K["Weight and activation precision"]
 L["KIVI / KVQuant"] --> M["KV precision"]
 N["Speculative sampling"] --> O["Draft and verify"]
 D --> P["Joint serving optimization"]
 E --> P
 F --> P
 G --> P
 I --> P
 K --> P
 M --> P
 O --> P
~~~

연결선은 시스템 문제의 관계다. 모든 연구 사이의 직접 계승·인용 관계를 주장하지 않는다.

| 최초 공개/발표 | 원전 | 핵심 문제 |
|---|---|---|
| 2019 | [Megatron-LM](https://arxiv.org/abs/1909.08053) | layer 내부 tensor 분할 |
| 2021 | [Switch Transformers](https://arxiv.org/abs/2101.03961) | sparse expert 활용 |
| 2022 | [Orca](https://www.usenix.org/conference/osdi22/presentation/yu) | iteration-level scheduling |
| 2022 | [FlashAttention](https://arxiv.org/abs/2205.14135) | HBM 중간 행렬 이동 |
| 2022 | [GPTQ](https://arxiv.org/abs/2210.17323), [SmoothQuant](https://arxiv.org/abs/2211.10438) | weight/activation 양자화 오차 |
| 2022–23 | [Speculative Decoding](https://arxiv.org/abs/2211.17192) | autoregressive step 가속 |
| 2023 | [AWQ](https://arxiv.org/abs/2306.00978) | 중요 channel의 weight 보존 |
| 2023 | [PagedAttention](https://arxiv.org/abs/2309.06180) | variable-length KV allocation |
| 2023 | [Splitwise](https://arxiv.org/abs/2311.18677) | P/D 단계별 자원 특성 |
| 2023 | [SGLang](https://arxiv.org/abs/2312.07104) | 구조화 프로그램과 prefix 재사용 |
| 2024 | [DistServe](https://arxiv.org/abs/2401.09670) | 단계 분리와 SLO goodput |
| 2024 | [KVQuant](https://arxiv.org/abs/2401.18079), [KIVI](https://arxiv.org/abs/2402.02750) | 저정밀 KV 저장 |
| 2024 | [Sarathi-Serve](https://arxiv.org/abs/2403.02310) | chunked prefill과 latency-throughput |
| 2024 | [Mooncake](https://arxiv.org/abs/2407.00079) | KV 중심 분리 배포 |
| 2024 | [DeepSeek-V3](https://arxiv.org/abs/2412.19437) | MoE, MLA, MTP 등의 조합 |

<br>

## 2026-12-16 구현 동향

vLLM 공개 문서에는 FP4 및 다양한 KV 압축 형식, context parallel 조합, EPLB placement, SD 및 async KV load 관련 scheduler 제약 등이 설명된다. 공식 최신 문서와 production tag는 다를 수 있으며 옵션 목록만으로 모든 조합의 성능·안정성을 확정할 수 없다.

[정밀도 지원](https://docs.vllm.ai/en/latest/features/quantization/) · [Engine Arguments](https://docs.vllm.ai/en/latest/configuration/engine_args/) · [EP](https://docs.vllm.ai/en/latest/serving/expert_parallel_deployment/) · [Context Parallel](https://docs.vllm.ai/en/stable/serving/context_parallel_deployment/) · [Metrics](https://docs.vllm.ai/en/latest/usage/metrics/).

이 문서는 원전의 문제와 접근을 연결하는 개론이다. 모든 논문의 전문 분석과 실험 재현을 수행한 것은 아니다. [SD 원전 계보](../../inference/speculative-decoding/10-paper-map.md)와 [Attention 최신 구현](../../llm/attention/08-runtime-and-backends.md)에서 세부 연구를 이어간다.
