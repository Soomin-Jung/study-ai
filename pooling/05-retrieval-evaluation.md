# 05. 검색, 점수와 평가

[목차](README.md) · [Decision](../decision/README.md)

정규화 벡터를 brute-force로 비교하면 N×d개의 곱과 덧셈이 발생한다. N=1M,d=1024, FP32라면 원본 벡터만 4.096GB(약 3.81GiB)다. 인덱스·metadata·복제는 별도다. ANN은 정확한 최근접 결과 일부를 포기하고 비용을 낮춘다. HNSW는 그래프 탐색, IVF는 partition 후보 제한, PQ는 벡터 압축을 이용한다. 실제 복잡도는 데이터·파라미터에 의존한다.

BM25 등 lexical retrieval은 단어 일치와 희귀 단어 신호를 이용한다. Dense 검색은 의미 표현을 활용한다. Hybrid는 서로 다른 score scale을 직접 더하기보다 정규화하거나 RRF처럼 순위를 결합할 수 있다.

~~~math
\mathrm{RRF}(d)=\sum_r\frac{1}{k+\mathrm{rank}_r(d)}
~~~

k는 smoothing 상수다. 원 점수의 크기를 무시하는 장점과 score gap 정보를 잃는 단점이 있다.

| 지표 | 정의 | 의미 |
|---|---|---|
| Recall@K | K개 중 찾은 관련 문서 수 / 전체 관련 문서 수 | 누락 여부 |
| Precision@K | K개 중 관련 문서 수 / K | 후보 순도 |
| MRR@K | 첫 정답 순위의 역수 평균, 없으면 0 | 첫 정답 위치 |
| nDCG@K | DCG / ideal DCG | 관련도 등급과 순위 반영 |

~~~math
DCG@K=\sum_{i=1}^K\frac{2^{rel_i}-1}{\log_2(i+1)}
~~~

log discount는 뒤 순위의 기여를 완만하게 줄인다. 2^rel-1은 높은 관련 등급을 강조하는 gain 선택이지 모든 응용의 유일한 정답은 아니다. 이상 DCG가 0인 경우 평가 규칙을 명시한다.

평가에서는 query별 관련도 라벨, 길이/언어/도메인 분포, hard negatives, ANN recall, reranker 이전/이후 metric, p95 latency, 메모리와 비용을 동시에 기록한다. retrieval Recall@K가 낮으면 reranker를 개선하기 전에 후보 생성부터 점검한다.

후속: [Serving](06-serving.md), [아키텍처](../architecture/README.md).
