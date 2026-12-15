# GPU kernel의 병목을 측정하는 법

[목차](README.md) · [GPU metrics](../gpu/06-metrics-and-observability.md)

<br>

## Roofline

연산량 F FLOP, 이동량 B bytes, 연산 성능 P FLOP/s, 대역폭 W byte/s라고 하자. arithmetic intensity(산술 집약도)는 I=F/B다. 이상적으로 달성 가능한 연산률은 min(P,I×W) 이하다. 여기서 B가 HBM인지 L2인지에 따라 비교할 대역폭이 다르다.

![개념적 roofline](assets/roofline.svg)

가상의 장치에서 P=100 TFLOP/s, W=2 TB/s라면 경계는 50 FLOP/byte다. I=5라면 메모리 대역폭 상한 10 TFLOP/s, I=100이면 연산 peak 100 TFLOP/s가 이상 상한이다. 이는 특정 GPU 측정치가 아니다.

<br>

## 도구의 역할

Nsight Systems는 CPU/GPU 타임라인, launch 사이 공백, 통신, synchronization을 관찰한다. Nsight Compute는 개별 kernel의 memory throughput, instruction, warp stall, occupancy 등을 심층 분석한다. 시스템 전체의 병목과 개별 kernel의 병목을 분리한다. Profiling은 자체 overhead를 일으킬 수 있으므로 production latency와 동일하다고 가정하지 않는다.

| 관찰 | 가능성 |
|---|---|
| kernel 사이 GPU idle | CPU launch, queue, dependency, synchronization |
| memory throughput 높고 compute 낮음 | memory-bound 가능성 |
| 낮은 occupancy | register/shared memory 제약 가능성 |
| 통신 kernel 또는 collective 대기 | topology, 불균형, 동기화 |
| batch별 kernel shape 변화 | graph fallback 또는 다른 kernel 선택 가능성 |

원전: [Nsight Compute](https://docs.nvidia.com/nsight-compute/NsightCompute/), [Nsight Systems](https://docs.nvidia.com/nsight-systems/).
