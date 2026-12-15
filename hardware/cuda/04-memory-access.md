# 메모리 접근과 coalescing

[목차](README.md) · [메모리 계층](03-memory-hierarchy.md)

<br>

## 같은 128바이트를 읽어도 비용은 다르다

32개 warp lane이 각각 4-byte float를 읽으면 유효 데이터는 128 bytes다. 그러나 주소가 연속적이면 필요한 메모리 transaction을 적게 만들 수 있고 주소가 멀리 흩어져 있으면 transaction 수가 늘어난다. Coalescing(메모리 접근 병합)은 warp의 global memory 접근을 가능한 적은 transaction으로 결합하는 동작이다.

![연속 접근과 stride 접근](assets/coalescing.svg)

위 그림은 실제 transaction 크기를 단정하지 않고 주소의 분포만 보여준다. 정렬, cache, element 크기, compute capability에 따라 transaction의 세부 조건이 달라진다.

<br>

## 행렬의 shape와 stride

row-major 행렬 A[M,N]에서 A[i,j]의 선형 index는 i×N+j다. 같은 행에서 j가 연속되면 인접 주소를 읽고, 같은 열에서 i가 연속되면 stride N만큼 떨어진 주소를 읽는다. transpose는 수학적으로 축 교환이지만 메모리 stride가 달라지므로 kernel 성능에는 다른 영향을 준다.

<br>

## Shared memory bank conflict

공유 메모리는 여러 bank로 나뉜다. 서로 다른 주소가 동일 bank에 몰리면 일부 접근이 직렬화될 수 있다. transpose kernel에서 shared memory tile에 padding을 넣는 이유 중 하나는 stride가 bank 배치와 맞물리는 충돌을 줄이기 위해서다. 동일 주소 broadcast 등 예외와 아키텍처별 규칙이 있다.

원전: [CUDA Best Practices: coalesced access](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/), [Writing SIMT Kernels](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html).
