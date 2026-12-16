# Computer Systems & Operating Systems — 컴퓨터 시스템과 운영체제

[홈](../README.md) · [하드웨어](../hardware/README.md) · [배포 최적화](../deployment/fundamentals/README.md)

GPU 추론은 GPU만으로 실행되지 않는다. CPU가 요청을 처리하고, 운영체제가 스레드와 메모리를 배치하고, 드라이버가 GPU 작업을 제출하며, 패브릭이 데이터를 전달한다. 이 계층을 이해해야 모델이 느린 상황과 호스트가 느린 상황을 구별할 수 있다.

<br>

## 학습 지도

| 장 | 내용 |
|---|---|
| [01. CPU와 명령어 집합](01-cpu-isa.md) | Intel/AMD/NVIDIA Grace, x86-64/Arm64, SIMD, ABI |
| [02. CPU의 실행과 메모리 계층](02-cpu-memory.md) | core, SMT, cache, DRAM, coherence, bandwidth |
| [03. NUMA와 자원 지역성](03-numa.md) | socket, node, distance, first touch, CPU/memory binding |
| [04. 서버 토폴로지와 패브릭](04-topology-and-fabric.md) | PCIe, root complex, UPI, Infinity Fabric, NVLink-C2C, NVSwitch |
| [05. Linux 실행 모델](05-linux-execution.md) | process/thread, system call, interrupt, scheduler, affinity |
| [06. 가상 메모리와 I/O](06-virtual-memory-and-io.md) | page table, TLB, hugepage, mmap, pinned memory, DMA |
| [07. 커널·드라이버·ABI](07-driver-and-runtime.md) | kernel module, CUDA driver/runtime, OFED, IOMMU/ACS |
| [08. 컨테이너와 자원 격리](08-containers-and-cgroups.md) | namespace, cgroup, CPU throttling, Kubernetes NUMA |
| [09. 시스템 관측과 병목 분석](09-observability.md) | /proc, PSI, perf, numastat, GPU-NIC topology |
| [10. GPU 서버 배치 설계](10-serving-placement.md) | x86 서버/Grace 계열, CPU-GPU-NIC locality, 운영 비교 |
| [11. 기술과 원전 지도](11-reference-map.md) | Linux, CPU, NVIDIA, Kubernetes 공식 근거 |

~~~mermaid
flowchart TD
 A["Application: tokenizer, API, scheduler"] --> B["OS: processes, threads, virtual memory"]
 B --> C["Kernel and device drivers"]
 C --> D["CPU cores and host memory"]
 C --> E["GPU, HBM, NIC"]
 D --> F["NUMA and CPU socket interconnect"]
 E --> G["PCIe / NVLink / network fabric"]
 F --> G
 G --> H["Inference latency, bandwidth and capacity"]
~~~

예시는 가상 토폴로지와 공개 자료에 기반한다. 실제 장비의 NUMA 구성, 드라이버 모드, PCIe/NVLink 경로는 모델명이나 CPU 종류만으로 확정하지 않는다.

<br>

[하드웨어 통신 심화](../hardware/interconnect/README.md) — 전기 신호에서 PCIe·BIOS·NUMA 경로·HCA·InfiniBand switch·GDRDMA까지.
