# Inference & runtime

[홈](../README.md) · [LLM](../llm/README.md) · [Hardware](../hardware/README.md) · [Deployment](../deployment/README.md)

추론 엔진은 요청을 token sequence와 tensor로 변환하여 device memory, 실행 순서, sampling, 상태를 관리한다.

~~~mermaid
flowchart TD
 A[API frontend] --> B[Tokenizer and template]
 B --> C[Admission queue]
 C --> D[Scheduler]
 D --> E[KV allocation and model runner]
 E --> F[GPU kernels]
 F --> G[Logits and sampling]
 G --> H{Finished}
 H -->|No| D
 H -->|Yes| I[Release state and return]
~~~

Prefill은 입력 토큰을 처리하고 attention state를 형성한다. Decode는 출력 토큰을 순차 생성한다. full causal attention에서 KV cache는 이전 K,V를 보관해 매 decode step에서 다시 projection하지 않도록 하지만 과거 KV를 읽는 비용은 남는다. continuous batching은 서로 다른 요청의 진행 단계를 함께 스케줄한다. CUDA graph는 반복 실행의 CPU launch overhead를 줄이는 수단이며 메모리와 shape 제약이 있다.

대표 dense KV cache의 논리 크기:

~~~math
B_{\mathrm{KV}}=2L\,T\,H_{\mathrm{kv}}\,d_h\,s
~~~

L=layer 수, T=token 수, H_kv=KV head 수, d_h=head dimension, s=element bytes. MHA/GQA/MQA의 차이를 표현하지만 MLA, recurrent state, sliding window, block padding, TP 복제 및 allocator overhead는 따로 모델링해야 한다.

Inference의 정본은 일반 엔진 원리와 실제 vLLM 구현을 구분한다. 구현은 [vLLM 공식 문서](https://docs.vllm.ai/)와 고정 버전 코드를 대조한다. [Pooling](../pooling/06-serving.md)은 생성형 decode와 다른 요청 종류다.

<br>

## 심화 교재

- [Speculative decoding](speculative-decoding/README.md)
- [Scheduler와 token budget](../deployment/optimization/01-scheduler-token-budget.md)
- [Cache state와 capacity](../deployment/optimization/02-cache-state-capacity.md)
- [CUDA graphs와 compilation](../deployment/optimization/03-cuda-graphs-and-compilation.md)
- [추론 엔진의 실행 수명주기](engine-lifecycle.md)
