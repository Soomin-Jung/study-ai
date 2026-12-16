# 하드웨어 통신

[하드웨어](../README.md) · [컴퓨터 시스템](../../systems/README.md) · [배포 최적화](../../deployment/fundamentals/README.md)

데이터는 논리적인 tensor에서 시작해 실제 메모리 controller, 장치 주소, transaction, serial link와 switch를 통과한다. 각 구간에서 유한한 전송률, 왕복 지연, buffer, flow control 및 경합이 존재한다. 소프트웨어의 처리량을 이 물리적 경로에 연결한다.

<br>

## 읽는 순서

| 장 | 내용 |
|---|---|
| [01. 전기 신호와 물리 링크](01-signals-and-links.md) | 전압, 전송선, SerDes, NRZ/PAM4, BER, FEC |
| [02. PCIe의 transaction과 버스](02-pcie-transactions.md) | PHY, Data Link, TLP, credit, config space, BDF, BAR, MMIO |
| [03. BIOS와 PCIe 제어](03-firmware-and-pcie-control.md) | enumeration, bifurcation, link training, ACS, IOMMU, AER |
| [04. NUMA·홉·토폴로지의 비용](04-topology-and-bottlenecks.md) | root complex, switch, CPU fabric, min-cut, 경합 |
| [05. HCA와 GDRDMA](05-hca-and-gdrdma.md) | HCA 내부 queue, DMA, memory registration, ordering |
| [06. InfiniBand 스위치와 패브릭](06-infiniband-switch.md) | 물리 포트, ASIC, SM, LID, VL, credit, Clos, SHARP |
| [07. 물리 병목의 계측](07-measurement.md) | PCIe/AER, BER/FEC, port counters, host/GPU RDMA, NCCL |
| [08. 계산으로 경로 설계](08-path-budget.md) | direction, lane width, read credits, oversubscription, PDD |

~~~mermaid
flowchart LR
 A["GPU HBM"] --> B["GPU memory controller / PCIe endpoint"]
 B --> C["PCIe switch or root complex"]
 C --> D["HCA DMA / transport"]
 D --> E["SerDes / cable"]
 E --> F["IB switch ASIC"]
 F --> G["Remote HCA"]
 G --> H["Remote PCIe"]
 H --> I["Remote GPU HBM"]
~~~

물리 계층에서 실제 신호를 보기 위해서는 oscilloscope, BERT 등의 전문 계측 장비가 필요하다. Linux와 vendor tool에서는 링크 협상 결과, error counter, topology 및 전송 성능을 관측하여 간접 추론한다. 이 둘을 혼동하지 않는다.

2026-12-17 공식 자료 기준. 모든 그림과 계산은 별도 표시가 없는 한 원리 설명용 가상 모델이다. 실제 서버 BIOS와 firmware, HCA, switch ASIC, cable 및 kernel 조합에서 확인한다.

[PCIe/NVLink 심화](../gpu/10-pcie-nvlink-nvswitch.md) · [RDMA 심화](../gpu/11-rdma-and-gpudirect-rdma.md) · [IB/RoCE 심화](../gpu/12-infiniband-roce-and-hardware.md).
