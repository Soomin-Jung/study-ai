# 06. Pooling serving과 API 계약

[목차](README.md) · [Inference](../inference/README.md) · [Deployment](../deployment/README.md)

생성형 autoregressive 요청은 prefill 뒤에 token-by-token decode가 이어진다. 일반적인 sequence embedding 또는 cross-encoder scoring은 필요한 입력 forward와 pooling/head 계산으로 끝난다. 생성용 decode loop와 그에 따른 streaming output KV 수명주기가 필요하지 않다. 단, 모델별 attention cache와 prefix reuse 지원은 별도 확인한다.

vLLM 공식 문서에서 pooling runner는 embed, classify 및 모델별 token-wise task 등을 지원한다. scoring은 모델 구조에 따라 embedding similarity, cross-encoder score, late interaction 등으로 달라진다. scoring과 reranking은 응용 계약이며 항상 독립 모델 architecture를 의미하지 않는다. 정확한 옵션·API·지원 모델은 배포 버전 문서와 config를 대조한다.

| API 범주 | 입력 | 출력 |
|---|---|---|
| embeddings | text 또는 지원되는 multimodal input | 벡터 |
| score | query/document 또는 pair | pair 점수 |
| rerank | query, documents | 순위와 score |
| classify | sequence | class logits/probabilities (계약에 따름) |

입력 길이 L, batch B에 대한 full attention의 dense score 연산은 대략 O(B L² d), projection/FFN은 O(B L d²) 계열이다. 실제 sparse/linear attention은 다르다. Cross-encoder에서 query 하나와 K개 후보의 합성 길이가 각각 L_i라면 pair forward가 K개 생긴다. batching은 launch와 hardware utilization을 개선하지만 총 작업을 없애지는 않는다.

검증 항목: tokenizer/template, pooling type, normalization, EOS/last token, truncation, score activation, multimodal preprocessing, token budget, batching, CPU preprocessing, output shape, HF reference parity. 재현 가능성을 위해 모델 revision과 engine version을 고정하고 작은 입력에서 점수 차이와 순위 차이를 모두 비교한다.

공식 문서: [vLLM pooling](https://docs.vllm.ai/en/latest/models/pooling_models/), [scoring](https://docs.vllm.ai/en/latest/models/pooling_models/scoring/). 확인일 2026-12-16; latest URL은 변경될 수 있다.
