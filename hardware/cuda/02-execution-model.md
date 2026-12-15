# Thread, block, grid와 warp

[목차](README.md) · [Host와 device](01-host-device.md)

<br>

## 소프트웨어의 작업 단위와 물리 장치를 구분하기

Thread(스레드)는 논리적인 실행 주체, block(블록)은 서로 협력할 수 있는 스레드 그룹, grid(그리드)는 한 kernel launch의 전체 block 집합이다. Streaming Multiprocessor(스트리밍 멀티프로세서, SM)는 물리적으로 스레드 그룹을 실행하는 GPU 내부 장치다.

~~~mermaid
flowchart TD
 G["Grid: kernel launch"] --> B0["Block 0"]
 G --> B1["Block 1"]
 G --> B2["Block 2"]
 B0 --> W0["Warp 0: 32 threads"]
 B0 --> W1["Warp 1: 32 threads"]
 B1 --> W2["Warps"]
 B2 --> W3["Warps"]
 W0 --> SM0["SM: execution resources"]
 W1 --> SM0
 W2 --> SM1["Another SM"]
 W3 --> SM2["Available SM"]
~~~

하나의 block은 일반적으로 하나의 SM에 배치되며 같은 SM에서 여러 block이 동시에 상주할 수 있다. block 배치 순서는 일반적으로 보장되지 않는다. block 내부에서는 shared memory와 synchronization을 이용해 협력할 수 있다.

<br>

## Warp와 SIMT

NVIDIA CUDA의 warp는 일반적으로 32개의 스레드를 묶어 실행하는 단위다. Single Instruction, Multiple Threads(단일 명령 다중 스레드, SIMT)는 동일한 명령 흐름을 여러 스레드에 적용하지만 각각의 register와 index를 갖게 한다.

조건문으로 warp 안의 일부 스레드가 다른 분기를 선택하면 warp divergence(워프 분기)가 생긴다. 서로 다른 경로의 실행이 필요해 유효 lane 수가 줄어들 수 있다. 최신 아키텍처의 independent thread scheduling이 모든 divergence 비용을 제거하는 것은 아니다.

<br>

## Occupancy의 의미

Occupancy는 SM에서 상주하는 활성 warp 수를 지원 가능한 최대 warp 수와 비교한 비율이다. thread/block 구성, register 수, shared memory 사용량, 하드웨어 제한에 따라 달라진다. occupancy가 높으면 메모리 대기 등을 다른 warp로 숨길 여지가 늘 수 있지만 높은 occupancy 자체가 최대 성능을 보장하지 않는다.

원전: [CUDA SIMT kernels](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html).
