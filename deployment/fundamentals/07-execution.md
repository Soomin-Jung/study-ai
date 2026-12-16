# 실행 최적화: Kernel, Graph와 SD

[개론](README.md) · [CUDA](../../hardware/cuda/README.md) · [CUDA Graph 심화](../optimization/03-cuda-graphs-and-compilation.md)

<br>

## 같은 모델이라도 다른 kernel을 실행한다

Attention backend는 attention type, head dimension, mask, dtype, KV layout, GPU compute capability에 따라 선택된다. GEMM backend 역시 weight 및 activation dtype, shape, quantization layout에 따라 달라진다. FlashAttention은 IO 효율, PagedAttention은 KV block 관리와 해당 계산 경로에 관련된다. 모델 architecture 변경과 kernel 구현 변경은 구별한다.

~~~mermaid
flowchart TD
 A["Model graph and tensor shapes"] --> B["Operator dispatch"]
 B --> C["Backend and kernel"]
 C --> D["GPU execution"]
 A --> E["Compilation / graph capture"]
 E --> B
~~~

Kernel Fusion(커널 융합)은 중간 tensor의 HBM 왕복 및 launch를 줄인다. Compilation(컴파일)은 연산 그래프를 최적화하고 실행 코드를 만든다. CUDA Graph는 반복 작업의 launch graph를 capture/replay하여 제출 비용을 줄인다. 셋은 관련되지만 동일하지 않다.

<br>

## CUDA Graph의 비용

실제 batch shape와 capture shape가 다르면 padding 또는 fallback이 생길 수 있다. 많은 shape를 capture하면 replay 범위를 넓힐 수 있지만 graph memory가 증가하고 startup 시간이 길어질 수 있다. MBT와 MNS의 변경은 runner buffer와 capture shape에 영향을 줄 수 있다. mode와 지원 범위는 버전별로 확인한다.

<br>

## SD와 Dual Batch Overlap

SD는 target의 여러 position을 함께 검증하여 비싼 실행을 여러 확정 토큰에 분담한다. draft time, verify time, acceptance length와 추가 memory가 손익을 결정한다. [확률적 정확성](../../inference/speculative-decoding/03-exact-sampling.md) · [비용 유도](../../inference/speculative-decoding/04-acceptance-and-cost.md).

Dual Batch Overlap(이중 배치 중첩, DBO)은 microbatch를 나누어 가능한 계산과 통신을 중첩한다. EP 통신 대기를 숨길 수 있지만 dependency, 추가 buffer, resource contention 때문에 완전 overlap을 보장하지 않는다. PDD는 자원 분리, DBO는 실행 중첩, SD는 autoregressive step 효율이라는 서로 다른 문제다.

<br>

## 관측으로 선택한다

CPU timeline의 GPU idle gap, kernel launch 수, graph fallback, compute 및 memory activity, collective duration을 분리한다. kernel 하나의 속도가 증가해도 end-to-end 병목이 그대로일 수 있다. 반대로 연산량이 같아도 launch와 통신을 줄여 latency가 개선될 수 있다.

공식: [Attention backend 지원](https://docs.vllm.ai/en/stable/design/attention_backends/), [vLLM 최적화](https://docs.vllm.ai/en/latest/configuration/optimization/), [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/).
