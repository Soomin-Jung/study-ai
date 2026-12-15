# Attention의 상태와 물리 비용

[목차](README.md) · [GPU 메모리](../../hardware/cuda/03-memory-hierarchy.md) · [분산 추론](../../deployment/parallelism-and-kv.md)

<br>

## 세 개의 서로 다른 비용

Parameter(매개변수)는 요청에 공통인 weight다. KV cache(Key-Value Cache, 키-값 캐시)는 과거 토큰의 projection 결과다. Workspace(작업 공간)는 kernel 실행 중 필요한 임시 데이터다. 모델 weight가 HBM에 올라간 뒤에도 요청의 길이와 동시성에 따라 나머지 두 항목이 변한다.

아래 표의 H_q는 query head 수, H_kv는 KV head 수, d는 head dimension(헤드 차원), T는 이전 토큰 수, L은 해당 층 수, b는 원소당 bytes다. K와 V 차원이 같다는 가정이다.

| 계열 | 논리적 요청 상태 | 현재 query가 조회하는 범위 |
|---|---|---|
| MHA (Multi-Head Attention, 다중 헤드 어텐션) | 2LTH_qdb | 전체 T |
| MQA (Multi-Query Attention, 다중 질의 어텐션) | 2LTdb | 전체 T |
| GQA (Grouped-Query Attention, 그룹 질의 어텐션) | 2LTH_kvdb | 전체 T |
| SWA (Sliding Window Attention, 슬라이딩 윈도 어텐션) | 최대 2Lmin(T,W)H_kvdb, 실제 eviction 시 | 최대 W |
| MLA (Multi-head Latent Attention, 다중 헤드 잠재 어텐션) | LT(r+d_rope)b, 예시 latent layout | 전체 또는 선택 위치 |
| recurrent linear attention | L H_s d_k d_v b_s + 기타 상태, 일반적 예 | 압축 상태 |

MLA의 r은 KV latent dimension, d_rope는 별도로 저장하는 위치 키의 차원이다. H_s와 b_s는 recurrent state의 head 수와 원소 크기다. 실제 state shape, cache alignment, block rounding, convolution, allocator, TP 복제는 별도로 산정한다.

<br>

## 예시: 왜 6 GiB가 되는가

48개 full-attention layer, 8 KV heads, d=128, BF16(Brain Floating Point 16-bit, 16비트 부동소수점) 2 bytes, T=32768인 가상의 모델을 사용한다.

~~~math
2\times48\times32768\times8\times128\times2
=6{,}442{,}450{,}944\ \mathrm{bytes}=6\ \mathrm{GiB}
~~~

![가상 GQA 모델의 상태 크기](assets/kv-growth-gqa.svg)

동일한 가정에서 MHA에 query heads가 32개라면 24 GiB, MQA라면 0.75 GiB다. GQA로 KV를 줄여도 query heads가 동일하면 모든 과거 위치의 score/value 계산이 같은 비율로 줄지는 않는다.

<br>

## Prefill과 decode FLOPs

길이 N의 causal prefill에서는 유효한 query-key 쌍이 N(N+1)/2개다. query head당 score 내적과 value 가중합은 쌍당 약 4d FLOPs이므로 본체 비용은 약 2H_q d N(N+1) FLOPs이다. mask 계산, exp, reduction, projection 및 kernel의 실제 tile 작업은 제외했다.

Decode에서 현재 query 하나는 T개의 과거 키를 읽는다. 같은 가정에서 약 4H_qTd FLOPs이다. KV cache는 이전 K,V projection의 재계산을 피하지만 조회 비용 자체를 제거하지 않는다.

메모리 이동량과 FLOPs를 각각 측정해야 한다. 이론적 하한은 연산량/연산률과 이동량/대역폭으로 평가하며 실제 실행은 kernel, 통신, 스케줄링에 의해 더 느려질 수 있다.

[FlashAttention](../../papers/flashattention-2022.md) · [GPU 커널](../../hardware/cuda/08-llm-kernels.md).
