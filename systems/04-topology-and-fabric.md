# 서버 토폴로지와 패브릭

[목차](README.md) · [NUMA](03-numa.md) · [GPU interconnect](../hardware/gpu/10-pcie-nvlink-nvswitch.md)

<br>

## Fabric이라는 단어의 범위

Topology(토폴로지)는 장치와 연결의 구조다. Fabric(패브릭)은 여러 endpoint를 연결하고 데이터를 전달하는 interconnect(상호 연결망)의 시스템을 가리킨다. 동일한 용어가 CPU 내부, CPU socket 간, GPU 간, 서버 간 네트워크에 사용된다.

| 계층 | 대표 기술 | 역할 |
|---|---|---|
| CPU 내부/소켓 간 | Intel UPI, AMD Infinity Fabric, Grace SCF | CPU·메모리·coherence 연결 |
| CPU-device | PCIe, NVLink-C2C | GPU/NIC/NVMe 또는 coherent chip 연결 |
| GPU-GPU | PCIe P2P, NVLink, NVSwitch | GPU memory 접근과 collective |
| 서버-서버 | InfiniBand, Ethernet/RoCE | NIC를 통한 통신 |

UPI(Ultra Path Interconnect, 초고속 경로 상호 연결), SCF(Scalable Coherency Fabric, 확장 가능 일관성 패브릭), PCIe(Peripheral Component Interconnect Express, 고속 주변 장치 연결), C2C(Chip-to-Chip, 칩 간 연결), RoCE(RDMA over Converged Ethernet, 이더넷 기반 원격 직접 메모리 접근)는 역할과 범위가 다르다. Infinity Fabric의 실제 구성은 AMD 제품 세대마다 다르다.

<br>

## PCIe root complex와 switch

Root complex(루트 복합체)는 CPU/memory subsystem을 PCIe hierarchy와 연결한다. PCIe switch는 여러 장치 경로를 fan-out한다. GPU와 NIC가 동일 switch 아래인지, 다른 root complex인지, 다른 NUMA node인지에 따라 peer-to-peer 경로와 병목이 달라질 수 있다.

PCIe Gen4의 16 GT/s에서 128b/130b encoding을 적용한 x16의 단방향 이론 전송률은 16e9×128/130×16/8≈31.5 GB/s다. 실제 payload는 protocol overhead, negotiated speed/width와 다른 traffic에 따라 작다. Gen5 x16은 같은 방식에서 약 63 GB/s다. 양방향 합산 bandwidth와 단방향 수치를 구분한다.

<br>

## 일반 GPU 서버와 Grace coherent 시스템

![일반 PCIe 기반 서버와 Grace 계열의 개념 비교](assets/host-gpu-fabric.svg)

일반 x86 GPU 서버의 CPU-device 연결이 PCIe이고 GPU 사이에는 NVLink/NVSwitch가 있을 수 있다. Grace Hopper 및 Grace Blackwell 계열은 CPU와 GPU 사이의 cache-coherent NVLink-C2C를 사용한다. CPU LPDDR과 GPU HBM은 물리적으로 다른 메모리 계층이며 unified address space 또는 coherence가 동일 latency·동일 bandwidth를 의미하지 않는다.

NVIDIA 공개 자료에서 GH200의 C2C는 최대 900 GB/s 양방향 합산 사양으로 소개된다. 단방향 실측과 동일하지 않으며 다른 Grace 세대에 그대로 적용하지 않는다. GPU HBM을 OS NUMA memory로 노출하는 모드와 driver 관리 CDMM(Coherent Driver-based Memory Management, 일관성 드라이버 기반 메모리 관리) 모드가 존재한다. 실제 드라이버 및 플랫폼 설정을 확인한다.

<br>

## 실제 topology matrix 읽기

~~~bash
nvidia-smi topo -m
nvidia-smi topo -mp
nvidia-smi topo -cpu
lspci -tv
lspci -nn
~~~

| 대표 표기 | 경로 의미 |
|---|---|
| PIX | 하나의 PCIe switch 경유 |
| PXB | 여러 PCIe switch 경유, host bridge 제외 |
| PHB | PCIe host bridge 경유 |
| NODE | 동일 NUMA node의 host bridge 사이 연결 경유 |
| SYS | NUMA node 사이 SMP interconnect 경유 |
| NV# | 여러 NVLink의 결합 경로 |

표기는 NVIDIA 도구 버전의 legend를 우선한다. CPU Affinity/NUMA Affinity는 장치 지역성을 나타내는 힌트이며 GPU 번호가 CUDA_VISIBLE_DEVICES로 재정렬될 수 있다. NIC의 PCI BDF(Bus Device Function, 버스·장치·함수 주소)와 NUMA node도 대조한다.

공식: [nvidia-smi](https://docs.nvidia.com/deploy/nvidia-smi/), [Grace Hopper architecture](https://developer.nvidia.com/blog/nvidia-grace-hopper-superchip-architecture-in-depth/), [coherent memory modes](https://developer.nvidia.com/blog/understanding-memory-management-on-hardware-coherent-platforms/), [DCGM topology](https://docs.nvidia.com/datacenter/dcgm/latest/learn/core-services/topology-and-links.html).

[물리 링크와 PCIe transaction](../hardware/interconnect/02-pcie-transactions.md) · [NUMA·홉과 병목](../hardware/interconnect/04-topology-and-bottlenecks.md).
