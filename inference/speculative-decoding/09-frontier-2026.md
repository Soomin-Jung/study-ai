# 2026년 하반기: 병렬 Draft의 의존성 복원과 파이프라이닝

확인 기준: 2026-12-16. 공개 원전·초록·개발자 문서에서 확인한 대표 연구이며 전체 신규 논문의 완전한 목록이 아니다. 발표일과 production support는 별개다.

[목차](README.md) · [DFlash](07-mtp-and-parallel.md) · [DSpark](08-dspark.md)

<br>

## 서로 다른 두 종류의 병렬화

첫 번째는 한 draft block 안의 여러 위치를 동시에 처리하는 micro-level parallel drafting이다. 두 번째는 현재 block을 target이 검증하는 동안 다음 draft를 준비하는 macro-level pipelining이다.

~~~mermaid
flowchart TD
 A["Sequential draft → verify"] --> B["Parallel positions within a block"]
 B --> C["Recover causal dependency within block"]
 B --> D["Overlap next draft with current verification"]
 C --> E["Better accepted prefix per cost"]
 D --> E
~~~

이 그림은 연구 문제의 분류이며 특정 논문 간 직접 계승·인용 관계를 주장하는 것이 아니다.

<br>

## xPress (2026-08-03)

[xPress: Parallel Refinement for Diffusion Drafters](https://arxiv.org/abs/2608.02438)는 독립적인 position sampling이 만들어내는 조합 불일치를 lightweight causal refiner(인과 정제기)로 해결하려 한다. 미래 후보 블록을 한 위치씩 순차 보정하기보다 병렬 정제로 서로의 의존성을 반영하는 접근이다. 논문은 Qwen3-8B의 7개 benchmark에서 DFlash 대비 평균 accepted length 약 30% 증가와 평균 약 1.3배 throughput을 보고했다. 수치의 보편화는 피한다.

<br>

## DFlash 2 (2026-08-18 기술 공개)

[DFlash 2 개발팀 기술 글](https://inco.ai/blog/dflash2/)은 후보의 좋은 token이 이미 높은 순위에 있을 수 있지만 선택 과정에서 일관된 sequence로 만들지 못하는 문제와, 뒤쪽 위치의 후보 자체가 약해지는 문제를 구분한다. Selector와 block-local two-tap dynamic convolution(두 탭 동적 합성곱)으로 개선을 시도한다.

~~~math
y_t=k_{t,0}\odot x_t+k_{t,1}\odot x_{t-1}
~~~

이는 같은 블록의 이전 위치 representation을 반영하되, 모든 위치가 이전 layer의 입력을 기반으로 병렬 계산하도록 한다. DSpark의 실제 샘플 token을 사용하는 순차 Markov correction과 다른 접근이다. 위 식은 기술 글의 convolution을 설명하는 형태이며 selector의 세부 동작은 원문을 따른다. 학술 논문과 동일한 수준의 검증을 거쳤다고 단정하지 않는다.

<br>

## Verification-Aware Training (2026-08-31)

[VAT](https://arxiv.org/abs/2608.30135)는 inference에서 첫 거부 이후 token들이 버려진다는 사실을 draft 학습에 반영한다. 각 학습 sample에서 verification을 모사하여 acceptance 결과를 학습 신호에 포함하고, 고정된 offset별 가중치를 수정한다. EAGLE-3와 DFlash의 architecture를 변경하지 않고 학습 목적에 적용할 수 있는 방향이다.

<br>

## Wavefront (2026-11-23)

[Wavefront](https://arxiv.org/html/2611.31638v1)는 DSpark의 순차 correction이 base prediction을 자주 변경한다는 관찰에서 시작한다. 큰 LM head 대신 학습된 저랭크 base로 초기 후보를 만들고, 같은 block의 앞쪽 전체를 조건으로 보정하는 head에 더 많은 표현력을 배정한다. 몇 차례의 Jacobi iteration으로 병렬 정제를 수행한다.

Jacobi iteration의 일반적인 형태는 x_i^(n+1)=F_i(x^(n))이다. 모든 i가 직전 반복의 상태를 사용하면 한 반복에서 함께 계산할 수 있다. 한 번의 반복으로 반드시 올바른 전체 후보가 만들어지는 것은 아니며 최종 target verification은 여전히 필요하다. 연구팀은 고정 pass 수를 사용한 CUDA Graph 실행 및 Qwen3 계열 throughput 개선을 보고했다. 이 논문은 11월의 공개 preprint로 production 적용은 별도로 확인해야 한다.

<br>

## 검증과 Draft를 겹치는 방향

[When Parallel Drafter Meets Parallel Speculative Decoding (2026-09-23)](https://arxiv.org/abs/2609.27396), [Parallel-Parallel Speculative Decoding, PaPaSpec (2026-11-27)](https://arxiv.org/abs/2611.37439), [HeadStart (2026-12-03)](https://arxiv.org/abs/2612.06227)는 서로 다른 방식으로 drafting과 verification의 시간적 의존성을 줄이는 연구다. 현재 round의 정확한 확정 prefix를 알기 전 다음 후보를 준비하면 예상이 틀렸을 때 재계산이나 상태 rollback 비용이 생길 수 있다. 독립 자원 및 실행 overlap을 가정하면 직렬 비용 T_d+T_v를 max(T_d,T_v) 근처로 줄일 가능성이 있지만 resource contention과 불일치 비용을 제외한 이상 모델이다.

<br>

## 12월에 확인한 추가 연구

- [Beyond the Drafting Boundary (2026-12-03)](https://arxiv.org/abs/2612.05672): verifier와 정렬된 draft subnet으로 self-speculation을 개선하는 방향.
- [Coherent Parallel Drafting for Speculative Decoding in Looped Language Models (2026-12-11)](https://arxiv.org/abs/2612.19421): looped language model의 반복 정제 과정과 stochastic sampling 사이의 불일치를 분석하는 연구.

이 항목은 공개 초록 기반 연구 동향이다. 상세 수식 및 결과 검증은 별도 원문 리뷰가 필요하다.

<br>

## 엔진 지원과 논문을 분리해서 읽기

[vLLM 공식 SD 문서](https://docs.vllm.ai/en/latest/features/speculative_decoding/)와 [Speculators 알고리즘 선택 가이드](https://docs.vllm.ai/projects/speculators/en/latest/user_guide/algorithms/decision_guide/)에는 EAGLE-3, P-EAGLE, DFlash, DFlash2, DSpark, MTP 등의 선택지가 설명된다. Speculators에서 훈련할 수 있는 것과 특정 vLLM tag에서 실제로 실행할 수 있는 것은 다르다. Dynamic SD 및 Adaptive Verification의 목적도 별개다.

실제 환경에서는 정확한 engine tag, model/drafter revision, attention backend, GPU architecture, dtype, batch별 accepted length, TTFT/ITL, throughput, KV state, target verify 비용을 대조한다. preprint의 최고 speedup만 보고 엔진이나 방법을 선택하지 않는다.
