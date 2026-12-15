# 긴 문맥의 대안: 압축 상태와 선택적 조회

[목차](README.md) · [Linear/recurrent attention](03-linear-recurrent-attention.md) · [Sparse/compressed attention](04-local-sparse-compressed-hybrid.md)

<br>

## 결합법칙을 이용한 상태 만들기

softmax를 제거하고 점수를 특징 함수의 내적으로 표현할 수 있는 경우를 생각한다. φ(q)와 φ(k)는 각각 query/key의 feature map(특징 사상)이다. value를 열벡터로 두면

~~~math
S_t=\sum_{j\le t}\phi(k_j)v_j^T,\quad
z_t=\sum_{j\le t}\phi(k_j)
~~~

로 정의할 수 있다. 출력은

~~~math
o_t=\frac{S_t^T\phi(q_t)}{z_t^T\phi(q_t)}
~~~

이다. 분모는 0이 아니어야 하고, 특징 함수가 선택한 커널에 의존한다. 상태는 S_t=S_{t-1}+φ(k_t)v_tᵀ로 갱신된다. 원래 softmax를 임의로 이 식으로 치환하면 같은 모델이 되는 것은 아니다.

~~~mermaid
flowchart LR
 K["New key"] --> U["Outer product / update"]
 V["New value"] --> U
 P["Previous matrix state"] --> U
 U --> S["Updated state"]
 Q["Query"] --> R["Read via matrix-vector product"]
 S --> R
~~~

<br>

## Delta rule은 왜 기존 기억을 먼저 읽는가

정규화된 key k, value v, 이전 상태 S를 가정한다. 현재 기억이 반환하는 v̂=Sᵀk와 실제로 기록할 값 v의 차이를 이용해 S를 수정한다.

~~~math
S'=S+\beta k(v-S^Tk)^T
~~~

β는 write strength(기록 강도)다. kᵀk=1이라면 S'ᵀk=(1-β)Sᵀk+βv가 된다. β=1이면 이 key에 대한 현재 조회값이 v가 된다. 다른 key와의 간섭은 남는다. Gated DeltaNet(게이트 델타넷)은 감쇠와 보정을 결합하고, Kimi Delta Attention(Kimi 델타 어텐션, KDA)은 더 세밀한 채널별 감쇠를 사용한다.

Kimi Linear (2025)는 KDA와 global attention을 결합한 설계를 보고했다. 2026년 Gated DeltaNet-2 연구는 erase gate와 write gate의 분리를 탐구한다. 2026년 7월 비교 연구의 결과는 해당 350M 모델·15B 토큰 실험에 한정하며 대형 production 모델의 우열로 일반화하지 않는다.

<br>

## 저장을 줄이는 것과 읽기를 줄이는 것은 다르다

Sliding window는 최근 일정 범위를 조회하며, 구현이 오래된 KV를 제거할 때 저장량도 제한할 수 있다. Sparse attention(희소 어텐션)은 조회 위치를 선택하지만 모든 원본 KV를 유지할 수도 있다. Compressed attention(압축 어텐션)은 여러 위치 또는 특징을 압축 표현으로 저장한다. Recurrent attention(순환 어텐션)은 이전 이력을 고정 크기의 상태로 접는다.

| 설계 | 잠재적 이득 | 남는 비용 |
|---|---|---|
| 선택적 조회 | score/value 계산과 읽기 감소 | indexer, gather, 원본 저장 |
| 시퀀스 압축 | 저장·조회 위치 감소 | 압축·복원, 정보 손실 |
| 고정 크기 recurrence | 길이에 독립적인 층별 decode 상태 | 상태 읽기·쓰기, 간섭, prefill scan |
| hybrid | global lookup과 recurrent state의 결합 | 여러 cache 유형 및 kernel dispatch |

원전: [Linear Transformers (2020)](https://arxiv.org/abs/2006.16236), [Gated DeltaNet (2024)](https://arxiv.org/abs/2412.06464), [Kimi Linear (2025)](https://arxiv.org/abs/2510.26692), [Gated DeltaNet-2 (2026)](https://arxiv.org/abs/2605.22791), [비교 연구 (2026)](https://arxiv.org/abs/2607.07953). 후자의 두 연구는 공개 초록 기반 동향 소개이며 독립 재현 결과가 아니다.
