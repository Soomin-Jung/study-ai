# 추론 엔진의 실행 수명주기

[목차](README.md) · [Attention](../llm/attention/README.md) · [Scheduler](../deployment/optimization/01-scheduler-token-budget.md)

Frontend는 tokenizer, chat template, multimodal preprocessing, sampling config를 정리한다. Scheduler는 요청별 token budget과 상태를 관리하고 model runner는 실행 batch, input tensor, position, attention metadata를 구성한다. Kernel이 forward를 계산하면 logits processor와 sampler가 다음 토큰을 선택한다. Engine은 EOS, stop sequence, length, abort를 검사하고 state를 반환한다. 특정 엔진의 class 명칭과 동작은 해당 버전 소스로 확인한다.

~~~mermaid
stateDiagram-v2
    [*] --> Waiting
    Waiting --> Running: admission and allocation
    Running --> Running: scheduler step
    Running --> Waiting: preemption or transfer wait
    Running --> Finished: stop or length
    Waiting --> Aborted: cancel
    Running --> Aborted: cancel
    Finished --> [*]
    Aborted --> [*]
~~~

상태도는 개념 모델이며 실제 vLLM enum을 복제한 것은 아니다. KV block, prefix reference, transfer lease, sampling state는 각각 수명이 다르다. cancellation과 error 경로에서도 참조를 해제해야 한다.

<br>

## Prefill과 decode

N=prompt token 수, D=hidden size. dense projection의 행렬곱 X[N,D] W[D,D_out] 비용은 multiply-add를 2 FLOPs로 세면 2ND D_out. attention score QKᵀ는 head별 Q[N,d_h] K[N,d_h]에서 N×N score를 만든다. causal mask로 허용된 쌍은 N(N+1)/2이지만 실제 kernel FLOPs는 구현에 의존한다. decode는 새 query 한 개와 이전 T개의 key를 비교하므로 head당 score 연산은 약 2Td_h FLOPs. 이전 KV를 읽어야 하므로 cache traffic은 T에 따라 늘어난다.

decode batch B에서는 weight를 여러 요청이 재사용할 수 있다. batch가 작으면 weight bandwidth가 지배적인 경우가 많고, 긴 context에서는 KV traffic의 비중이 증가할 수 있다. prefill 역시 항상 compute bound인 것은 아니다. [GPU memory](../hardware/gpu/03-memory-and-data-movement.md)로 FLOPs/bytes와 kernel 효율을 평가한다.

Paged attention은 variable-length state를 block 단위로 관리한다. contiguous allocation 대비 fragmentation과 재배치 부담을 줄일 수 있으나 block table, tail slack 및 allocator 비용이 남는다. prefix caching은 계산 재사용, KV offload는 tier 이동, PDD는 실행 자원 분리를 해결한다.

원전: [PagedAttention](https://arxiv.org/abs/2309.06180), [Orca](https://www.usenix.org/conference/osdi22/presentation/yu), [FlashAttention](https://arxiv.org/abs/2205.14135). 후속: [배포와 KV](../deployment/parallelism-and-kv.md).
