# Pooling, embeddings, scoring and ranking

[홈](../README.md) · [수학](../mathematics/README.md) · [VLM](../vlm/README.md) · [Decision](../decision/README.md)

생성 모델이 토큰을 출력한다면 pooling 계열은 입력으로부터 표현, 점수 또는 분류 결과를 계산한다. 단, 모든 retrieval 모델이 토큰을 단일 벡터로 축약하지는 않는다.

| 장 | 질문 |
|---|---|
| [01. 표현과 pooling](01-representation-pooling.md) | token hidden state가 어떻게 하나의 벡터가 되는가? |
| [02. Bi-encoder와 학습](02-bi-encoder.md) | 거대한 문서 집합을 어떻게 검색하는가? |
| [03. Cross-encoder와 late interaction](03-cross-and-late-interaction.md) | 쿼리와 문서의 관계를 언제 계산하는가? |
| [04. Vision embedding](04-vision-embedding.md) | 이미지와 언어는 어떤 손실로 같은 공간에 정렬되는가? |
| [05. 검색, 점수와 평가](05-retrieval-evaluation.md) | 검색 효율과 순위 품질을 어떻게 검증하는가? |
| [06. Serving](06-serving.md) | vLLM pooling runner의 계약과 비용은? |
| [07. 계보와 원전](07-paper-lineage.md) | 논문이 해결한 제약과 발전 방향은? |
| [실습](labs.py) | pooling, cosine, CE, MaxSim, ranking metric 계산 |

~~~mermaid
flowchart LR
 Q[Query] --> E[Query encoder]
 D[Corpus] --> F[Document encoder]
 F --> X[Vector index]
 E --> X
 X --> K[Top K candidates]
 Q --> R[Cross encoder]
 K --> R
 R --> S[Ranked candidates]
 S --> G[Generation or action]
~~~

Pooling 연산, 모델 architecture, retrieval 알고리즘, API 명칭은 다른 층의 개념이다. 이 구분을 유지한다.

<br>

## 심화

- [임베딩 모델의 표현과 학습](08-embedding-models.md)
- [Reranking과 순위 손실](09-ranking-losses.md)
