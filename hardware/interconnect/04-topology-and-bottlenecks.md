# NUMA, 하드웨어 홉과 물리 병목

[목차](README.md) · [NUMA](../../systems/03-numa.md) · [GPU 내부 통신](../gpu/10-pcie-nvlink-nvswitch.md)

<br>

## Hop이라는 단어는 어떻게 사용해야 하나

Hop(홉)은 보통 한 전달 단계 또는 link를 넘어가는 것을 뜻한다. IB에서는 switch hop 수, PCIe에서는 switch/bridge 경유, CPU fabric에서는 socket/die 간 이동을 각각 명시하는 편이 정확하다. 서로 다른 protocol의 hop 수를 더해 동일한 latency 단위로 사용할 수 없다.

~~~mermaid
flowchart LR
 A["GPU 0"] --- S0["PCIe switch 0"]
 N0["HCA 0"] --- S0
 S0 --- R0["Root / NUMA 0"]
 R0 --- U["Socket interconnect"]
 U --- R1["Root / NUMA 1"]
 R1 --- S1["PCIe switch 1"]
 S1 --- B["GPU 1"]
 S1 --- N1["HCA 1"]
 A -. "Optional NVLink" .- B
~~~

GPU0→HCA0의 직접 P2P가 지원된다면 switch 내부에서 전달할 수 있다. GPU0→HCA1 경로는 root/CPU interconnect를 통과하거나 peer access가 지원되지 않을 수 있다. 단, NUMA 정보 자체가 실제 PCIe route를 보장하지 않는다. GPU0→GPU1에 별도의 NVLink가 존재한다면 CPU NUMA를 횡단하는 PCIe 대신 NVLink가 payload 경로가 될 수 있다.

<br>

## 같은 NUMA가 이득인 조건

CPU worker가 local memory에 descriptor, pinned buffer 및 network metadata를 할당할 때 remote memory 접근을 줄일 수 있다. HCA와 GPU가 같은 root complex 또는 switch에 있으면 P2P 가능성과 경로 효율이 개선될 수 있다. 같은 NUMA node라도 서로 다른 root port 및 공유 uplink의 제약이 존재한다.

따라서 다음 세 가지 locality는 서로 다르다.

- CPU thread ↔ host memory locality
- GPU ↔ GPU peer topology
- GPU ↔ HCA peer topology

NVIDIA topology의 PIX/PXB/PHB/NODE/SYS/NV#는 경로 분류다. 실측 latency나 대역폭 순위를 보장하는 숫자가 아니다. [토폴로지 읽기](../../systems/04-topology-and-fabric.md).

<br>

## 왜 가장 좁은 구간이 병목인가

payload S가 직렬 경로의 각 link를 통과하고 정상상태 pipeline이 형성되면 지속 전송률은 이상적으로 가장 작은 유효 capacity 이하이다.

~~~math
B_{\rm path}\le\min(B_1,B_2,\ldots,B_n)
~~~

가상 예: GPU HBM 3 TB/s → PCIe Gen4 x16 31.5 GB/s → HCA 400 Gb/s=50 GB/s → switch port 50 GB/s. HBM이 3 TB/s여도 이 route의 이상적 상한은 PCIe 구간의 31.5 GB/s다. 실제 HCA가 GPU에서 읽을 때는 non-posted request, tag 및 completion overhead도 영향을 준다.

![구간별 유효 상한의 예](assets/path-capacity.svg)

여러 flow가 하나의 uplink를 공유하면 합산 요구량이 uplink capacity를 넘을 수 없다. 그래프의 cut(절단면)을 가로질러야 하는 전체 traffic의 상한은 해당 cut의 유효 link capacity 합이다. 방향과 동시 공유를 명시한다.

<br>

## 홉이 많으면 반드시 느린가

첫 도착 시간은 propagation, PHY/forwarding pipeline, serialization, queueing 및 protocol의 영향을 받는다. 작은 packet은 hop 고정 지연에 민감하고 큰 message는 안정 상태의 throughput에 민감하다. store-and-forward와 cut-through의 forwarding 방식이 달라지면 payload의 일부가 수신되기 전후에 다음 hop 전송이 시작된다. 모든 hop의 S/B를 무조건 더하거나, 모든 상황에서 min(B)만 계산하는 것은 모두 부정확하다.

가상 shared uplink 32 GB/s에 24 GB/s flow 두 개가 유입되면 총 demand 48 GB/s다. 균등하게 배분된다는 가정하에서 각 16 GB/s 이하가 된다. upstream queue의 증가와 credit stall로 다른 flow도 영향을 받을 수 있다.

공식: [GPUDirect RDMA topology](https://docs.nvidia.com/cuda/gpudirect-rdma/), [Linux P2P](https://docs.kernel.org/driver-api/pci/p2pdma.html), [NCCL troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html).
