# HCA의 데이터 경로와 GPUDirect RDMA

[목차](README.md) · [RDMA verbs 심화](../gpu/11-rdma-and-gpudirect-rdma.md)

<br>

## HCA는 단순한 케이블 연결 장치가 아니다

HCA(Host Channel Adapter, 호스트 채널 어댑터)는 InfiniBand host를 fabric에 연결하고 queue/transport, DMA, protection 및 packet 처리를 하드웨어에서 수행한다. ConnectX 같은 장치는 제품 모드에 따라 IB 또는 Ethernet/RoCE를 지원할 수 있다. DPU(Data Processing Unit, 데이터 처리 장치)는 별도 CPU 및 offload 환경을 포함할 수 있으며 모든 HCA가 DPU는 아니다.

~~~mermaid
flowchart TD
 A["Application / libibverbs"] --> B["Post Work Request / WQE"]
 B --> C["Doorbell via MMIO"]
 C --> D["HCA queue / DMA engine"]
 D --> E["Memory translation and key checks"]
 E --> G["Host DRAM or GPU HBM"]
 D --> T["Transport engine: packet / sequence / retry"]
 T --> P["Port SerDes"]
 P --> N["IB fabric"]
 D --> Q["CQE / Completion Queue"]
 Q --> A
~~~

QP(Queue Pair, 큐 쌍)는 Send Queue와 Receive Queue를 포함하는 transport context다. WR(Work Request, 작업 요청)은 프로그램이 게시하는 작업, WQE(Work Queue Element, 작업 큐 요소)는 adapter가 소비하는 descriptor다. CQ(Completion Queue, 완료 큐)와 CQE(Completion Queue Entry, 완료 큐 항목)는 작업 결과를 알린다. doorbell은 queue의 새 작업을 장치에 알리는 메커니즘이며 vendor 구현 세부사항은 다를 수 있다.

MR(Memory Region, 메모리 영역)을 등록하면 DMA 주소 및 권한 검사를 위한 정보가 준비된다. lkey/rkey는 local/remote 접근 권한과 연결된다. remote process가 매 operation을 직접 복사하지 않아도 되는 것이 one-sided RDMA의 장점이다.

<br>

## Host staging과 GPU 직접 경로

![Host staging과 GPU direct 경로](assets/gdr-path.svg)

일반적인 staging은 source GPU→host buffer→HCA, destination HCA→host buffer→GPU의 데이터 이동을 추가한다. GDRDMA(GPUDirect Remote Direct Memory Access, GPU 직접 원격 메모리 접근)는 적절히 등록된 GPU buffer를 HCA가 직접 DMA하는 경로를 제공한다. PCIe 방식에서는 HCA가 GPU aperture 등 접근 가능한 주소에 memory read/write를 발행한다. GPU의 SM이 payload 전체를 복사할 필요는 없지만 CPU의 setup, queue post, registration, synchronization은 여전히 존재할 수 있다.

GPU send 쪽에서 HCA는 GPU memory read의 completion을 받고, receive 쪽에서는 GPU memory에 write할 수 있다. PCIe read 왕복과 write 경로의 비대칭 때문에 같은 장비에서도 RDMA read/write 및 GPU send/receive 결과가 다를 수 있다. GDRDMA는 무조건 zero overhead라는 뜻이 아니다.

<br>

## 등록과 동기화는 물리 전송과 별개다

nvidia-peermem은 전통적인 peer-memory 경로에서 사용된다. DMA-BUF는 지원되는 kernel 및 driver/rdma-core 조합에서 GPU buffer의 공유 및 등록에 활용될 수 있다. 최근 NCCL은 조건을 충족하면 DMA-BUF를 선택할 수 있다. lsmod에서 nvidia-peermem이 없다는 이유만으로 GDRDMA 불가를 확정하지 않는다.

CUDA kernel의 write가 HCA에게 안전하게 보이는 시점, HCA write가 GPU kernel에 보이는 시점은 memory ordering과 synchronization 계약에 따른다. CQ completion을 임의의 GPU stream의 visibility와 동일시하지 않는다. 등록 영역 해제와 재사용에도 in-flight 작업의 수명을 고려한다.

공식: [GPUDirect RDMA programming](https://docs.nvidia.com/cuda/gpudirect-rdma/), [NCCL GDRDMA](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html), [rdma-core](https://github.com/linux-rdma/rdma-core), [perftest](https://github.com/linux-rdma/perftest).
