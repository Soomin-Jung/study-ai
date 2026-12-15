# Sentence-BERT (2019)

Reimers & Gurevych · [ACL 원전](https://aclanthology.org/D19-1410/)

검토 범위: 공개 초록 및 핵심 아이디어의 독립 해설. 논문 전체의 실험 재현은 아님.

<br>

## 문제와 해법

두 문장을 하나의 입력으로 처리하는 cross-encoder는 후보마다 모델 계산을 반복해야 한다. N개의 모든 문장쌍을 비교하면 N(N-1)/2번의 평가가 필요하다. 10,000개라면 49,995,000번이다. Sentence-BERT는 독립 인코딩과 문장 벡터의 유사도 계산으로 문제를 나눈다.

~~~mermaid
flowchart LR
 A[Sentence A] --> EA[Shared encoder]
 B[Sentence B] --> EB[Shared encoder]
 EA --> VA[Vector A]
 EB --> VB[Vector B]
 VA --> S[Cosine similarity]
 VB --> S
~~~

독립 인코딩은 문서 표현을 미리 계산할 수 있게 한다. 다만 모든 쌍의 벡터 비교까지 무료가 되는 것은 아니다. 검색 인덱스와 압축의 역할을 구분한다. 원 논문이 보고한 속도는 당시 하드웨어와 비교 모델에 종속된다.

[Pooling](../pooling/01-representation-pooling.md) · [Bi-encoder](../pooling/02-bi-encoder.md).
