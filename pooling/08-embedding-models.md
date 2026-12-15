# 임베딩 모델: 표현의 목적과 학습 방식

[Pooling 목차](README.md) · [Bi-encoder](02-bi-encoder.md)

<br>

## Token embedding과 문장 embedding

Token embedding은 token ID를 학습된 벡터로 대응시키는 입력 표현일 수도 있고, 모델의 각 token 위치에서 계산한 contextual representation(문맥 표현)일 수도 있다. Sentence embedding(문장 임베딩)은 문장이나 문서 전체를 비교할 수 있도록 만든 벡터다. 모든 hidden state가 좋은 retrieval embedding은 아니다.

~~~mermaid
flowchart LR
 T["Token IDs"] --> E["Embedding lookup"]
 E --> B["Contextual encoder"]
 B --> H["Hidden states: length × dimension"]
 H --> P["Pooling"]
 P --> V["Sequence embedding"]
 V --> N["Normalization if trained for it"]
~~~

임베딩의 목적은 압축 자체가 아니라 쿼리와 문서의 관련성이 벡터 공간의 비교 결과로 나타나도록 학습하는 것이다. 모델이 text pair를 어떤 방식으로 구성하고 positive/negative를 어떻게 사용했는지 확인해야 한다.

<br>

## 차원을 줄이는 것과 정보 손실

Matryoshka Representation Learning(마트료시카 표현 학습, MRL)은 여러 prefix dimension의 표현을 각각 학습 목표에 포함해 짧은 벡터도 유용하게 만드는 접근이다. 모든 임베딩의 뒤쪽 성분을 임의로 삭제하는 것과는 다르다.

~~~math
L=\sum_{d\in D}w_d L_d
~~~

D는 사용할 차원 집합, L_d는 처음 d개 성분을 이용한 손실, w_d는 가중치다. 저장량과 벡터 비교량을 줄일 수 있지만 차원별 품질은 데이터와 모델에 따라 검증해야 한다.

<br>

## 모델 계열을 읽는 기준

| 구조 | 표현의 특징 |
|---|---|
| SBERT | 문장 쌍에 대한 독립 인코딩과 비교 |
| DPR | query/passages의 dense retrieval |
| E5 계열 | 다양한 text pair에서 contrastive learning |
| BGE-M3 | dense, sparse, multi-vector retrieval을 함께 다루는 접근 |
| ColBERT | token 단위 late interaction |

구체적인 모델의 성능, instruction prefix, 차원, 최대 길이, 지원 dtype을 계열 명칭만으로 추측하지 않는다. 모델 카드와 공개 config, 학습 목적을 대조한다.

원전: [SBERT](https://arxiv.org/abs/1908.10084), [DPR](https://arxiv.org/abs/2004.04906), [E5](https://arxiv.org/abs/2212.03533), [BGE-M3](https://arxiv.org/abs/2402.03216), [MRL](https://arxiv.org/abs/2205.13147).
