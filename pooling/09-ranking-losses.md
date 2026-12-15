# Reranking 점수와 순위 손실

[Pooling 목차](README.md) · [Cross-encoder](03-cross-and-late-interaction.md)

<br>

## 분류, 점수, 순위는 서로 다른 문제다

점수는 비교의 기준이고 확률은 합 또는 사건에 대한 확률 공리를 만족하는 수량이다. ranking은 후보들의 상대적인 순서를 결정한다. 점수에 sigmoid를 적용해 0~1로 바꿨다고 관련성 확률이 되는 것은 아니다.

Pointwise loss는 후보 하나의 relevance label을 예측한다. Pairwise loss는 두 후보의 순서 차이를 학습한다. Listwise loss는 후보 집합 전체에서 상대적 순위를 학습한다.

~~~math
L_{\mathrm{pair}}=\ln(1+e^{-(s_+-s_-)})
~~~

s_+는 관련 문서 점수, s_-는 비관련 문서 점수다. Δ=s_+-s_-를 사용하면 Δ가 커질수록 loss가 줄어든다. 미분은 -1/(1+exp(Δ))다. 이미 잘 정렬된 쌍에는 작은 gradient가 생기고 순위가 뒤집힌 쌍에는 큰 수정 신호가 생긴다.

<br>

## Bi-encoder와 Cross-encoder가 다른 계산을 하는 이유

Bi-encoder는 query와 document를 독립적으로 인코딩하기 때문에 사전 계산한 문서 벡터를 재사용할 수 있다. Cross-encoder는 query와 document token을 하나의 모델 입력에서 상호작용시키므로 후보마다 새 forward가 필요할 수 있다. Late interaction은 문서 token 표현을 사전 계산하고 query token별 유사도를 나중에 결합한다.

~~~mermaid
flowchart TD
 Q["Query"] --> E["Bi-encoder"]
 D["Documents precomputed"] --> I["Vector index"]
 E --> I
 I --> K["Top-K"]
 Q --> C["Cross-encoder"]
 K --> C
 C --> S["Scores"]
 S --> R["Ordered results"]
~~~

Retriever가 관련 문서를 Top-K에 포함하지 않았다면 reranker는 그 문서를 복원할 수 없다. 후보 recall과 최종 rank metric을 따로 측정하는 이유다.

[검색 평가](05-retrieval-evaluation.md) · [vLLM scoring](06-serving.md).
