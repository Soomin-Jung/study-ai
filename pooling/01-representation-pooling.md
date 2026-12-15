# 01. 표현과 pooling

[목차](README.md) · [선형대수](../mathematics/03-linear-algebra.md)

텍스트 길이 n이 가변이면 encoder가 만든 hidden state H는 n×d다. 검색 인덱스에서 문서마다 고정 길이 벡터를 비교하려면 n축을 축약해야 한다. 이때 pooling이 필요하다. 단일 벡터로 축약하는 선택은 빠른 검색과 세부 정보 손실의 교환이다.

~~~math
v_{\mathrm{mean}}=\frac{\sum_{i=1}^{n}m_i h_i}{\sum_{i=1}^{n}m_i},\quad m_i\in\{0,1\}
~~~

m은 padding을 제외하는 mask이며 분모는 양수여야 한다. mean은 각 유효 토큰을 동일 가중치로 합친다. n이 다른 두 문장의 표현 크기를 단순 합보다 안정적으로 비교할 수 있지만 드물고 중요한 토큰을 희석할 수 있다.

| 방식 | 수학적 의미 | 한계 |
|---|---|---|
| CLS | 특별 위치의 상태를 선택 | 해당 상태가 학습 목표에 맞게 훈련되어야 함 |
| Last | 마지막 유효 토큰 상태 선택 | causal 모델에서 유용하나 EOS·padding·template에 의존 |
| Mean | mask 평균 | 위치별 가중치가 같음 |
| Max | 차원별 최댓값 | 서로 다른 토큰 성분이 섞이며 미분 경로가 제한됨 |
| Attention pooling | 학습한 가중치로 합 | 추가 파라미터와 계산; 가중치가 설명 가능성을 보장하지 않음 |
| Token embeddings | 축약하지 않음 | 인덱스·비교 비용 증가 |

예: H=[[1,0],[0,2],[8,8]], mask=[1,1,0]. mean=(0.5,1), max=(1,2), last=(0,2). padding을 무시하지 않으면 mean=(3,3.33)으로 왜곡된다.

벡터 정규화는 별개다. v/||v||는 방향을 보존하고 크기를 제거한다. 영벡터에서는 정의되지 않으며 구현은 epsilon 또는 명시적인 오류 처리를 둔다. 모델이 어떤 pooling·normalization으로 학습되었는지와 서빙 방식이 일치해야 한다. pooler를 교체한다고 검색 품질이 자동으로 개선되지 않는다.

후속: [Bi-encoder](02-bi-encoder.md), [Vision](04-vision-embedding.md), [Serving](06-serving.md).
