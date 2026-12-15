# GEMM과 tiling: 행렬곱을 GPU에 배치하기

[목차](README.md) · [행렬곱에서 QKV까지](../../llm/attention/00a-matrix-gemm-to-qkv-from-zero.md)

General Matrix-Matrix Multiplication(일반 행렬-행렬 곱셈, GEMM)은 Y=AB 같은 행렬곱을 계산하는 핵심 연산이다. A[M,K], B[K,N]이면 Y[M,N]의 한 원소는

~~~math
Y_{ij}=\sum_{k=1}^K A_{ik}B_{kj}
~~~

이다. i번째 행과 j번째 열의 대응 성분을 곱한 뒤 모두 더한다. multiply-add를 2 FLOPs로 계산하는 관례에서는 전체 약 2MKN FLOPs다.

<br>

## 왜 tile을 사용하는가

단순 kernel은 Y의 원소마다 A의 행, B의 열을 HBM에서 반복해 읽을 수 있다. 그러나 여러 출력 원소가 같은 A와 B의 데이터를 공유한다. Tile(타일, 부분 블록)은 일부 행과 열을 가까운 메모리에 적재하여 반복 사용하는 방식이다.

~~~mermaid
flowchart LR
 A["A tile: BM × BK"] --> S["Shared / registers"]
 B["B tile: BK × BN"] --> S
 S --> M["Multiply and accumulate"]
 M --> C["C tile: BM × BN"]
 C --> O["Repeat across K tiles"]
~~~

예: 16×16 A tile, 16×16 B tile을 한 번씩 읽어 16×16 output tile을 계산하면 한 단계에서 8192 FLOPs가 생긴다. FP16 2 bytes 기준 A와 B의 읽기만 1024 bytes이므로 이 단계의 이상적 집약도는 8 FLOP/byte다. 출력 기록, 다른 단계, cache miss, alignment는 제외했다.

Tile이 커지면 재사용이 늘 수 있으나 register/shared memory 사용량이 커져 occupancy가 줄 수 있다. 좋은 tile 크기는 dtype, matrix shape, GPU와 kernel에 따라 달라진다.

<br>

## Prefill과 decode의 shape 차이

Prefill에서 M은 동시에 처리할 입력 token 수, decode에서는 주로 현재 batch의 새 token 수에 대응한다. M이 작으면 큰 weight를 소수 token에 사용하게 되어 weight reuse가 낮아질 수 있다. 많은 decode 요청을 배치하면 이 재사용이 개선될 수 있다. 다만 KV traffic과 SLO, scheduler overhead를 함께 고려해야 한다.

원전: [CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/), [CUTLASS](https://github.com/NVIDIA/cutlass).
