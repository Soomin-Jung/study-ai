# 시스템 기술과 공식 근거 지도

[목차](README.md)

공식 자료 확인 기준: 2026-12-16. Linux 및 vendor 문서의 최신 페이지는 계속 갱신되므로 실제 OS/kernel/driver/firmware/engine 버전과 대조한다.

| 분야 | 원전 및 공식 자료 |
|---|---|
| CPU ISA | [Intel SDM](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html), [Arm A-profile](https://developer.arm.com/Architectures/A-Profile%20Architecture) |
| CPU-GPU coherence | [Grace Hopper architecture](https://developer.nvidia.com/blog/nvidia-grace-hopper-superchip-architecture-in-depth/), [Grace tuning](https://docs.nvidia.com/dccpu/grace-perf-tuning-guide/) |
| Linux NUMA | [Memory policy](https://docs.kernel.org/admin-guide/mm/numa_memory_policy.html), [cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) |
| Memory management | [Transparent Hugepage](https://docs.kernel.org/admin-guide/mm/transhuge.html), [coherent GPU memory modes](https://developer.nvidia.com/blog/understanding-memory-management-on-hardware-coherent-platforms/) |
| CPU scheduler | [Linux scheduler](https://docs.kernel.org/scheduler/index.html), [PSI](https://docs.kernel.org/accounting/psi.html) |
| GPU/NIC | [nvidia-smi](https://docs.nvidia.com/deploy/nvidia-smi/), [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/), [NCCL troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html) |
| Software compatibility | [CUDA compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/), [Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/) |
| Resource placement | [Kubernetes resource managers](https://kubernetes.io/docs/concepts/resource-management/resource-managers/), [Topology Manager](https://kubernetes.io/docs/tasks/administer-cluster/topology-manager/) |

<br>

## 읽는 순서와 구현의 연결

ISA는 binary와 CPU execution의 계약이고 NUMA는 locality를 나타내며 PCIe/NVLink/network fabric은 실제 장치 경로를 정의한다. OS scheduler와 memory policy는 이 물리 구조에 작업을 배치한다. container와 Kubernetes는 그 위에서 자원 범위와 admission을 제어한다. 각 계층의 용어를 동일한 개념으로 읽지 않는다.

이 교재는 공개 공식 문서와 독립적인 이론 계산을 기반으로 한다. 특정 장비의 BIOS, firmware, kernel, GDR, topology, Kubernetes 설정을 실측 검증하지 않았다.
