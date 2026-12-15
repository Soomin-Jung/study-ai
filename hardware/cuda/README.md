# CUDA와 GPU 커널

[하드웨어](../README.md) · [GPU 아키텍처](../gpu/README.md) · [추론 엔진](../../inference/README.md)

CUDA(Compute Unified Device Architecture, 통합 장치 계산 아키텍처)는 NVIDIA GPU에서 범용 병렬 계산을 실행하는 플랫폼과 프로그래밍 모델이다. 모델의 행렬곱이나 정규화가 실제 GPU에서 어떤 명령과 데이터 이동으로 바뀌는지 이해하는 데 초점을 둔다.

<br>

## 읽는 순서

| 장 | 핵심 |
|---|---|
| [01. Host와 device](01-host-device.md) | CPU가 GPU에 작업을 맡기는 과정 |
| [02. Thread, block, grid, warp](02-execution-model.md) | 수천 개 스레드의 실행 구조 |
| [03. 메모리 계층](03-memory-hierarchy.md) | register, shared memory, L1/L2, HBM |
| [04. 메모리 접근과 coalescing](04-memory-access.md) | 연속 접근, bank conflict |
| [05. GEMM과 tiling](05-gemm-tiling.md) | 행렬곱을 GPU에 배치하는 원리 |
| [06. Tensor Core와 수치 형식](06-tensor-cores.md) | 연산 장치와 precision |
| [07. Stream, event, graph](07-asynchronous-execution.md) | 비동기 실행과 launch 비용 |
| [08. Softmax, normalization, attention kernel](08-llm-kernels.md) | reduction, fusion, online softmax |
| [09. 프로파일링과 병목 분석](09-profiling.md) | roofline, occupancy, trace |
| [10. CUDA, Triton, PyTorch와 vLLM](10-software-stack.md) | 모델 코드에서 실행 장치까지 |

원전: [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/), [CUDA C++ Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/), [Nsight Compute](https://docs.nvidia.com/nsight-compute/). API와 하드웨어별 세부 조건은 해당 CUDA 버전 및 compute capability를 확인한다.
