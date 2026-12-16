# AI 추론 서버의 물리 배치 설계

[목차](README.md) · [패브릭](04-topology-and-fabric.md) · [분산 배포](../deployment/fundamentals/04-parallelism.md)

<br>

## 모델을 실행할 rank를 어디에 둘 것인가

가상 dual-socket 서버가 NUMA0에 GPU0/1과 NIC0, NUMA1에 GPU2/3과 NIC1을 연결한다고 가정한다.

~~~mermaid
flowchart TD
 C0["CPU / memory node 0"] --- C1["CPU / memory node 1"]
 C0 --- P0["PCIe root 0"]
 C1 --- P1["PCIe root 1"]
 P0 --- G0["GPU 0 / 1"]
 P0 --- N0["NIC 0"]
 P1 --- G1["GPU 2 / 3"]
 P1 --- N1["NIC 1"]
 G0 <-. "Optional GPU fabric" .-> G1
~~~

TP2의 GPU pair를 선정할 때 GPU 간 직접 경로와 bandwidth를 먼저 확인하고 CPU worker와 NIC의 locality도 함께 고려한다. NVSwitch로 GPU가 밀접하게 연결되어도 각 GPU의 CPU/NIC locality가 같다는 보장은 없다. EP에서는 rank 간 all-to-all traffic, PDD에서는 P-D KV transfer의 NIC/GPU 경로가 중요할 수 있다.

<br>

## x86 서버와 Grace 계열 비교

| 설계 축 | 일반적인 x86 + discrete GPU | Grace Hopper/Blackwell coherent 계열 |
|---|---|---|
| Host ISA | x86-64 | Arm64 |
| Host-device | 주로 PCIe | NVLink-C2C 기반 구성 |
| Host memory | 주로 DDR DIMM | Grace LPDDR 계열 |
| GPU HBM | device memory | 물리적으로 별도, coherent access 지원 |
| NUMA | socket/die/firmware 구성 | CPU memory 및 GPU memory 관리 모드에 따라 다름 |
| Software | amd64 host binary | arm64 host binary 및 dependency |

이 표는 대표 구성의 비교이지 모든 x86/Arm 서버의 보편적 특징이 아니다. HGX/DGX/NVL 및 OEM 설계는 서로 다르며 서버 단위와 superchip 단위를 혼동하지 않는다. CPU와 GPU의 coherent address space가 GPU HBM과 CPU memory를 동일 성능의 pool로 만든다는 뜻도 아니다.

<br>

## 물리 데이터 경로의 계산

가상 전송 payload가 8 GiB이고 NIC에서 GPU까지 경로의 가장 느린 유효 대역폭이 25 GB/s라면 이상적 이동 하한은 8×2^30/(25×10^9)≈344ms다. 링크 정격 100 GB/s를 사용해 계산하면 실제 병목을 놓칠 수 있다. 여러 hop의 지연, aggregate bandwidth, 양방향 수치, 다른 workload와의 경쟁을 구분한다.

<br>

## 배포 전 인벤토리

~~~bash
uname -m
uname -r
lscpu -e=CPU,NODE,SOCKET,CORE
numactl --hardware
nvidia-smi --query-gpu=index,uuid,pci.bus_id,name --format=csv
nvidia-smi topo -m
lspci -Dtv
rdma link
~~~

host와 container에서 CPU 허용 범위, GPU UUID/BDF, NIC mapping이 일치하는지 확인한다. GPU device index를 고정 물리 ID로 간주하지 않는다. CPU binding을 먼저 변경한 뒤 메모리를 할당하는 실험과 binding 없이 실행한 실험을 동일 조건에서 비교한다.

실제 측정은 CPU memory bandwidth/latency, GPU H2D/D2H, GPU P2P, NCCL collective, RDMA bandwidth, request SLO의 순서로 원인을 좁혀간다. 모든 조합을 동시에 변경하거나 운영 장비에서 isolation 설정을 임의로 제거하지 않는다.

공식: [Grace performance tuning](https://docs.nvidia.com/dccpu/grace-perf-tuning-guide/), [NCCL tuning](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/performance_and_tuning.html), [nvidia-smi](https://docs.nvidia.com/deploy/nvidia-smi/).
