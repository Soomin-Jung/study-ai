# Attention의 구현 경계와 2026년 서빙 기술

기술 확인 기준: 2026-12-16. 공식 문서와 공개 연구를 기준으로 한 설명이며 특정 배포의 실측 결과는 아니다.

[목차](README.md) · [CUDA](../../hardware/cuda/README.md) · [KV 전송](../../deployment/kv-transfer-and-offload.md)

<br>

## 모델, 커널, allocator는 다른 계층이다

~~~mermaid
flowchart TD
 A["Model: MHA / GQA / MLA / recurrent"] --> B["State layout and attention metadata"]
 B --> C["Backend selection: dtype, head size, GPU, mask"]
 C --> D["Kernel: tiled computation and reduction"]
 B --> E["KV block allocation / reuse"]
 E --> D
 D --> F["GPU memory and arithmetic"]
~~~

FlashAttention은 메모리 이동을 줄이는 attention 계산 알고리즘이며 PagedAttention은 KV의 논리적·물리적 block 관리와 이를 이용하는 계산 방식이다. 둘을 새로운 모델 attention 계열과 혼동하지 않는다. FlashAttention 계열도 버전별 지원 GPU, dtype, head size, mask가 다르다.

<br>

## DCP에서 partial attention을 합치는 이유

Decode Context Parallelism(디코드 문맥 병렬화, DCP)은 context를 분할하여 KV와 조회 작업을 여러 rank에 배치한다. 부분 결과의 단순 평균은 전체 softmax와 다르다. rank i의 최대 score m_i, 지수합 l_i, value 가중합 u_i를 보존하면 전체 max m에 맞춰 합칠 수 있다.

~~~math
m=\max_i m_i,\quad
o=\frac{\sum_i e^{m_i-m}u_i}{\sum_i e^{m_i-m}l_i}
~~~

이는 실수 연산에서 원래 full softmax와 동일한 결합이다. 통신에는 partial output과 normalization 통계가 필요하다. vLLM의 2026-08-07 기술 글은 partial output/LSE(Log-Sum-Exp, 로그 지수합)의 수집과 reduce-scatter 결합 방식을 설명한다. 실제 지원 그룹, TP와의 조합 및 collective는 버전·backend에 따라 검증해야 한다.

<br>

## 공식 지원 표를 읽는 순서

vLLM 공식 Attention Backend Feature Support 문서는 backend별 dtype, KV dtype, head size, attention 유형, DCP, compute capability 등의 지원 조건을 제공한다. 2026-12-16 확인한 문서에는 일반 attention과 MLA 및 DeepSeek V4 sparse MLA의 별도 backend가 기재되어 있다. 문서에 있다는 사실은 모든 GPU·모델 조합에서 동작한다는 보장이 아니다.

- 모델 config에서 layer별 attention 종류, Q/KV shape와 상태 dtype을 읽는다.
- 배포할 정확한 engine tag의 backend 지원 표를 대조한다.
- 초기화 로그 및 trace에서 선택된 kernel과 fallback을 확인한다.
- TTFT(Time to First Token, 첫 토큰까지의 시간), ITL(Inter-Token Latency, 토큰 간 지연), SLO(Service-Level Objective, 서비스 수준 목표) goodput, HBM 사용량 및 전송량을 함께 측정한다.

공식 자료: [vLLM backend 지원 표](https://docs.vllm.ai/en/stable/design/attention_backends/), [vLLM DCP 기술 글](https://vllm.ai/blog/2026-08-07-decode-context-parallelism), [Context parallel deployment](https://github.com/vllm-project/vllm/blob/main/docs/serving/context_parallel_deployment.md), [Transformers Attention Interface](https://github.com/huggingface/transformers/blob/main/docs/source/en/attention_interface.md).
