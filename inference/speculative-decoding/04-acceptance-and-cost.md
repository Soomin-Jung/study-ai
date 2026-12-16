# SD의 성능은 왜 acceptance만으로 결정되지 않는가

[목차](README.md) · [확률의 연쇄법칙](../../mathematics/06-probability-from-events.md) · [GPU와 GEMM](../../hardware/cuda/05-gemm-tiling.md)

<br>

## 수락률과 수락 길이

후보 수 K, 첫 i개 후보가 모두 수락된 사건 A_i를 정의한다. c_i=P(A_i|A_{i-1})는 앞 prefix가 살아남았다는 조건에서의 위치별 수락률이다. 따라서 P(A_i)=∏_{j=1}^i c_j다. 독립성을 가정하지 않아도 조건부 확률의 곱셈법칙으로 성립한다.

수락된 draft token 수를 N이라 하면 N은 각 위치까지 살아남았는지 나타내는 indicator의 합이다.

~~~math
\mathbb E[N]=\sum_{i=1}^K P(A_i)=\sum_{i=1}^K\prod_{j=1}^i c_j
~~~

정상적인 선형 round에서 항상 보정 또는 bonus token 하나를 확정한다고 가정하면 기대 commit 길이 τ=1+E[N]이다. EOS나 최대 길이 등의 경계는 별도다. 모든 c_i=α로 일정한 단순 모델에서는

~~~math
\tau=1+\alpha+\cdots+\alpha^K=\frac{1-\alpha^{K+1}}{1-\alpha},\quad \alpha\ne1
~~~

이다. α=1이면 τ=K+1이다.

![위치별 prefix 생존 확률](assets/prefix-survival.svg)

![후보 수 K와 기대 commit 길이](assets/commit-length.svg)

α=0.8, K=4이면 각 prefix 생존확률은 0.8, 0.64, 0.512, 0.4096이고 τ=3.3616이다. 모든 후보를 수락한 round 비율은 40.96%일 뿐이며, 평균 수락률과는 다르다. K를 무한히 늘려도 이 단순 모델의 τ는 5에 접근한다. 후보를 늘릴수록 새로 얻는 기대 토큰이 작아지는 이유다.

<br>

## 속도의 분자와 분모

기존 decode의 token당 평균 시간 T_base, SD의 round당 평균 draft 시간 T_d, verify 시간 T_v, 기타 시간 T_o를 사용한다. 일정한 조건에서 장기 평균 시간/commit token은

~~~math
T_{\rm SD}\approx\frac{T_d+T_v+T_o}{\tau},\qquad
S=\frac{T_{\rm base}\tau}{T_d+T_v+T_o}
~~~

이다. round마다 조건이 달라지면 전체 시간의 합/전체 commit 수를 사용한다. 개별 round 속도 비율의 단순 평균과 다르다.

가상 예: T_base=10ms, K=4, τ=3.36, T_d=4ms, T_v=13ms, T_o=1ms라면 약 1.87배다. K=8에서 τ=4.33이어도 전체 round가 48ms로 늘어나면 0.90배로 오히려 느리다. 모델의 accepted length가 개선되더라도 실제 가속이 보장되지 않는다.

![가상의 K별 속도 손익](assets/speedup-k.svg)

그림은 α=0.8, baseline=10ms, round 비용=10+1.2K+0.22K² ms라는 설명용 비용을 적용했다. 실측이나 최적 K 추천이 아니다.

<br>

## 왜 GPU에서 이득이 생기는가

작은 decode batch에서는 큰 weight를 읽고 계산하는 작업이 반복되며 메모리 대역폭이 지배적일 수 있다. 여러 query position을 한 forward에서 평가하면 weight를 재사용할 기회가 생기고 GEMM의 M 축이 커진다. 그러나 KV 조회, activation, attention score, MoE dispatch, LM head, sampling 및 kernel overhead는 후보 위치에 따라 늘어난다.

B개 요청이 같은 iteration에 K개 후보를 확인하면 대략 B(K+1)의 query positions를 평가할 수 있다. 실제 slot topology와 KV writes는 엔진별로 다르므로 이를 scheduler budget과 동일시하지 않는다.

이미 큰 배치에서 높은 arithmetic intensity를 달성한다면 추가 verification이 실제 compute를 많이 소비할 수 있다. 낮은 QPS에서 ITL을 개선하는 방법이 높은 QPS에서 throughput 또는 SLO goodput을 낮출 수 있는 이유다.

<br>

## 후보 하나를 더 검증하는 판단

설명용 비율 목적함수를 현재 기대 commit U, 비용 C로 둔다. 추가 후보의 기대 이득 ΔU와 비용 ΔC가 양수라면 (U+ΔU)/(C+ΔC)>U/C는 ΔU/ΔC>U/C와 동치다. 따라서 confidence가 높아도 추가 검증 비용이 너무 크면 효율이 떨어질 수 있다. 실제 DSpark scheduler는 논문의 hardware-aware 정책을 사용하며 위 식은 직관을 위한 일반적 유도다.

근거: [Leviathan et al.](https://arxiv.org/abs/2211.17192), [Speculative Decoding: Performance or Illusion?](https://arxiv.org/abs/2601.11580), [DSpark](https://arxiv.org/abs/2607.05147). 시스템 연구는 vLLM에서 다양한 batch와 workload를 분석했으며 verification이 비용의 큰 부분을 차지하고 acceptance가 요청·위치마다 달라진다고 보고했다. [vLLM token budget](02-vllm-token-budget-and-slot-topology.md).
