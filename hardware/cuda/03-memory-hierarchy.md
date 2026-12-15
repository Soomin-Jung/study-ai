# CUDA 메모리 계층

[목차](README.md) · [GPU 메모리](../gpu/03-memory-and-data-movement.md)

<br>

## 용량과 거리가 다른 이유

계산 장치 가까운 메모리는 접근 비용이 낮지만 제한된 면적에 구현해야 하므로 용량이 작다. GPU의 메모리 계층은 큰 데이터에서 자주 쓰는 작은 부분을 가까운 곳으로 옮겨 재사용하게 한다.

~~~mermaid
flowchart TD
 H["HBM / device global memory: large capacity"] --> L2["L2 cache: shared across SMs"]
 L2 --> L1["Per-SM L1 cache"]
 L2 --> S["Shared memory: programmer-managed"]
 L1 --> R["Registers: per-thread values"]
 S --> R
 R --> C["Arithmetic / Tensor Core"]
~~~

| 영역 | 접근 주체와 의미 |
|---|---|
| Register(레지스터) | 스레드의 국소 계산 상태 |
| Shared memory(공유 메모리) | 같은 block이 명시적으로 협력 |
| L1 cache(1차 캐시) | SM 가까운 hardware-managed cache |
| L2 cache(2차 캐시) | 여러 SM이 공유하는 cache |
| HBM(High Bandwidth Memory, 고대역폭 메모리) | 대용량 device memory |

Global memory는 프로그래밍 모델의 주소 공간이고 HBM은 물리적 구현이다. local memory는 이름과 달리 register 밖으로 spill되거나 주소를 요구하는 스레드별 데이터에 사용될 수 있으며 device memory를 거칠 수 있다.

<br>

## KV cache와 하드웨어 cache는 다르다

Key-Value Cache(키-값 캐시, KV cache)는 모델이 이전 토큰의 중간 상태를 재사용하기 위한 데이터 구조다. L1/L2 cache는 메모리 주소의 최근 또는 정책상 유용한 데이터 블록을 저장하는 하드웨어 구조다. KV cache가 HBM에 할당되어 있어도 일부 데이터가 L2에 일시적으로 올라올 수 있다.

하드웨어 cache hit는 물리 데이터 이동을 줄이고 KV prefix hit는 이전 모델 계산을 재사용한다. 두 지표를 혼동하면 병목을 잘못 판단할 수 있다.

[LLM의 KV 상태](../../inference/engine-lifecycle.md).
