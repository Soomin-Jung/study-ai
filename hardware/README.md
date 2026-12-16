# Hardware & computer systems

[홈](../README.md) · [Inference](../inference/README.md) · [Deployment](../deployment/README.md)

하드웨어를 모델의 계산·데이터 이동을 실현하는 물리적 계층으로 이해한다. CPU의 L1/L2/L3 cache와 GPU의 register/shared memory/L1/L2/HBM은 같은 이름을 쓰더라도 구성과 정책이 다르다. GPU에 CPU와 같은 범용 L3 cache가 있다고 가정하지 않는다.

~~~mermaid
flowchart TD
 A[Storage] --> B[Host DRAM]
 B --> C[PCIe or coherent link]
 C --> D[GPU HBM]
 D --> E[GPU L2]
 E --> F[SM L1 or shared memory]
 F --> G[Registers and compute units]
 D --> H[Peer GPU via NVLink or PCIe]
 H --> I[Network via NIC and fabric]
~~~

FLOPs는 연산 횟수, FLOP/s는 연산 속도, bytes/s는 bandwidth다. arithmetic intensity=FLOPs/bytes. Roofline의 이상 성능 상한 min(peak compute, intensity×memory bandwidth). 어떤 bytes를 세는지 명확히 하고, precision·sparsity·clock·kernel 조건을 대조한다. GEMM에서 tile은 on-chip data reuse를 증가시켜 HBM traffic을 줄이려는 설계다. GPU 간 collective와 네트워크는 별도의 roofline/latency 제약을 만든다.

하위 학습: GPU SM, warps, Tensor Cores, numeric formats, HBM/L2, PCIe/NVLink/NVSwitch, RDMA/GDR, InfiniBand/RoCE, NCCL collectives, topology, observability. CPU cache, NUMA, interrupt, I/O scheduling은 [컴퓨터 시스템과 운영체제](../systems/README.md)에서 다룬다.

## GPU 심화 교재

- [GPU Architecture 전체 지도](gpu/README.md)
- [CUDA execution과 SM](gpu/02-cuda-execution-model-and-sm.md)
- [메모리와 데이터 이동](gpu/03-memory-and-data-movement.md)
- [수치 정밀도와 Tensor Core](gpu/05-numerical-precision-and-tensor-cores.md)
- [PCIe·NVLink·NVSwitch](gpu/10-pcie-nvlink-nvswitch.md)
- [RDMA·GPUDirect RDMA](gpu/11-rdma-and-gpudirect-rdma.md)
- [InfiniBand·RoCE](gpu/12-infiniband-roce-and-hardware.md)
- [NCCL collectives](gpu/13-nccl-collectives-observability-labs.md)

<br>

## CUDA kernel과 GPU 프로그래밍

[CUDA 독립 교재](cuda/README.md) — Host/device, grid/block/warp, memory coalescing, GEMM tiling, Tensor Core, stream/event, kernel fusion, FlashAttention, profiling.

<br>

## 하드웨어 통신

[하드웨어 통신](interconnect/README.md) — 신호·SerDes·PCIe transaction·firmware·NUMA hop·HCA·InfiniBand switch·GDRDMA·물리 계측과 경로별 비용 계산.
