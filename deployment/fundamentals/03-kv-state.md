# KV cache의 데이터 타입과 상태 용량

[개론](README.md) · [Attention 상태의 수학](../../llm/attention/06-state-and-cost.md)

<br>

## weight와 KV cache를 따로 계산하는 이유

Key-Value Cache(키-값 캐시, KV cache)는 요청별 이전 토큰의 K,V 상태를 재사용한다. K,V head dimension이 같은 full attention의 논리 용량은 2LTHdb bytes다. L=layer 수, T=context 길이, H=KV head 수, d=head dimension, b=원소당 bytes다. GQA(Grouped-Query Attention, 그룹 질의 어텐션)는 H를 줄인다. MLA(Multi-head Latent Attention, 다중 헤드 잠재 어텐션)는 latent와 위치 상태를 저장하므로 별도 식을 사용한다. recurrent state(순환 상태)는 행렬과 convolution state를 별도 계산한다.

<br>

## dtype을 바꾸면 무엇이 달라지나

48층, KV head 8, d=128인 가상의 모델은 BF16 192 KiB/token, FP8 96 KiB/token을 쓴다. 32768 token에서 각각 6 GiB, 3 GiB다. 4bit raw payload는 1.5 GiB이나 scale과 padding은 제외한다.

![BF16 context별 용량](assets/kv-bf16.svg)

![FP8 context별 용량](assets/kv-fp8.svg)

24 GiB cache pool에 32Ki token 요청은 이상적으로 BF16 4개, FP8 8개가 들어간다. block rounding, 공유 prefix, rank layout 등은 제외했다. 수용량 두 배가 throughput 두 배라는 뜻은 아니다.

<br>

## KV 양자화의 오차

K의 오차 Δk는 query 내적에 qᵀΔk만큼 영향을 주고 softmax의 가중치를 바꾼다. V의 오차는 가중합에 직접 영향을 준다. KIVI(2024)는 K와 V의 서로 다른 양자화 축을 활용하며, KVQuant(2024)는 channel, RoPE 전 양자화, 비균일 형식 및 outlier 분리를 연구한다.

2026-12-16 vLLM 공식 설정에는 FP8 변형, per-token-head FP8/정수, NVFP4, MLA 특화 형식 및 저비트 압축 형식이 포함된다. 지원 목록에 존재한다고 특정 모델·GPU·backend·connector 조합에서 사용할 수 있다는 뜻은 아니다. recurrent state dtype도 따로 확인한다.

<br>

## Block과 수용량

block size B일 때 단순 sequence의 block 수는 ceil(T/B)다. prefix sharing과 reserved slot, hybrid cache group을 함께 봐야 한다. gpu_memory_utilization은 인스턴스 메모리 예산이며 GPU compute utilization이 아니다. max_model_len은 요청 길이 계약, max_num_seqs는 sequence 제한이다. 시작 로그의 cache capacity와 실제 사용률, preemption을 함께 확인한다.

원전: [KIVI](https://arxiv.org/abs/2402.02750), [KVQuant](https://arxiv.org/abs/2401.18079), [PagedAttention](https://arxiv.org/abs/2309.06180). 공식 [Quantized KV cache](https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/), [cache config](https://docs.vllm.ai/en/latest/api/vllm/config/cache/). [용량 심화](../optimization/02-cache-state-capacity.md).
