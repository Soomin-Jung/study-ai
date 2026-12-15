# 03. Cross-encoder와 late interaction

[목차](README.md) · [Bi-encoder](02-bi-encoder.md)

Bi-encoder의 문서 벡터는 query와 독립적이다. 덕분에 인덱스에 저장할 수 있으나 부정 표현, 숫자, 조건, 다의어의 쿼리별 중요도를 단일 벡터에 충분히 담지 못할 수 있다. Cross-encoder는 쿼리와 문서를 하나의 입력으로 인코딩한다.

~~~mermaid
flowchart TD
 A[Query] --> B[Joint input]
 C[Document] --> B
 B --> D[Transformer interaction]
 D --> E[Pooling or selected token]
 E --> F[Scalar relevance]
~~~

점수 s(Q,D)=wᵀh+b를 학습하는 분류 head, 또는 특정 토큰의 logit을 사용하는 decoder 기반 scoring 등 여러 구현이 있다. binary relevance에서는 sigmoid로 확률 형태를 만들 수 있으나 calibration 없이 실제 관련성 확률로 해석하면 안 된다. 점수의 정렬만 필요하면 단조 변환은 순서를 바꾸지 않는다.

정답/오답 pair에 binary cross entropy, positive/negative 쌍에는 pairwise logistic loss log(1+exp(-(s_pos-s_neg))), 여러 후보에는 listwise objective 등을 적용할 수 있다. 관련성 라벨과 순위 목적은 동일하지 않다.

<br>

## Late interaction

한 벡터에 모든 문서 정보를 압축하지 않고 query token 벡터 q_i와 문서 token 벡터 d_j를 유지한 채 검색 시 비교한다. ColBERT의 대표 MaxSim:

~~~math
s(Q,D)=\sum_i\max_j q_i^Td_j
~~~

각 query token이 가장 잘 맞는 document token을 선택한 뒤 합친다. 문서 표현을 미리 계산할 수 있고 token 수준 신호를 살릴 수 있다. 그러나 문서 길이와 token embedding 저장량, MaxSim 연산 비용이 늘어난다. 정확한 cross-attention의 대체물은 아니다.

| 구조 | 문서 사전 계산 | 쿼리-문서 상호작용 | 검색 비용 |
|---|---|---|---|
| Bi | 가능 | 단일 벡터 | dot/cosine 또는 ANN |
| Late | 가능 | token-level | token 비교·인덱스 |
| Cross | 일반적으로 불가 | 모델 내부 joint interaction | 후보마다 encoder 평가 |

N=1,000,000, K=100이라면 cross-encoder를 전체에 적용하는 대신 retrieval로 K개를 가져와 reranking한다. 검색에서 누락된 정답은 reranker가 복구할 수 없다. 원전: [Passage Re-ranking with BERT (2019)](https://arxiv.org/abs/1901.04085), [ColBERT (2020)](https://arxiv.org/abs/2004.12832).

후속: [검색 평가](05-retrieval-evaluation.md), [Serving](06-serving.md).
