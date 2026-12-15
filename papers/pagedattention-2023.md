# PagedAttention (2023)

Kwon et al. · [SOSP 원전](https://arxiv.org/abs/2309.06180)

검토 범위: 공개 초록 및 핵심 아이디어의 독립 해설. 논문 전체의 실험 재현은 아님.

<br>

## 문제와 해법

요청마다 길이가 다르고 생성 중 길이가 늘어난다. 최대 길이의 연속 KV 영역을 미리 예약하면 낭비와 fragmentation이 생긴다. PagedAttention은 논리 token block과 물리 KV block의 대응을 분리한다.

~~~mermaid
flowchart LR
 A[Logical token blocks] --> T[Block table]
 T --> P1[Physical block 3]
 T --> P2[Physical block 8]
 T --> P3[Physical block 1]
~~~

block size가 16이고 35개 token을 저장한다면 세 block이 필요하고 마지막 block에 13개 token 자리가 남는다. 이 예는 단일 sequence와 단순 할당을 가정한다. 실제 prefix sharing, eviction과 상태 layout은 별도다.

모델의 weight나 attention 연산량 자체를 줄이는 방법은 아니다. 메모리 할당과 상태 공유를 개선하여 배치 수를 늘리는 것이 목적이다. [Inference](../inference/engine-lifecycle.md).
