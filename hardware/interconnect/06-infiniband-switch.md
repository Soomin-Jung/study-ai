# InfiniBand 스위치와 패브릭의 물리 구조

[목차](README.md) · [IB/RoCE 심화](../gpu/12-infiniband-roce-and-hardware.md)

<br>

## 스위치 안에 무엇이 있는가

IB(InfiniBand)는 물리 링크, link flow control, addressing, transport, subnet management 등을 정의하는 통신 architecture다. 스위치 물리 장비에는 ASIC(Application-Specific Integrated Circuit, 주문형 반도체), port SerDes, forwarding/scheduling logic, buffer, 전원·냉각 및 관리 controller가 존재한다. ASIC의 구체적 crossbar, internal buffer 분할 및 arbitration 구현은 제품별로 다르며 공개 자료에 없는 내부 회로를 단정하지 않는다.

~~~mermaid
flowchart LR
 A["Cable / optical module"] --> B["Ingress PHY: SerDes, FEC"]
 B --> C["Packet parse and routing"]
 C --> D["Ingress/egress queue and switch fabric"]
 D --> E["Arbitration and credit check"]
 E --> F["Egress PHY"]
 F --> G["Next link"]
 H["Subnet Manager: routing / config"] -.-> C
~~~

Subnet Manager(서브넷 관리자, SM)는 topology discovery, LID(Local Identifier, 로컬 식별자) 할당 및 forwarding 설정 등을 담당한다. 일반 IB subnet의 unicast forwarding에는 LID 기반 LFT(Linear Forwarding Table, 선형 전달 테이블)가 사용된다. SM은 모든 payload packet을 소프트웨어로 중계하는 장치가 아니다. ASIC이 data path를 처리한다.

<br>

## 물리 포트와 link rate

NDR(Next Data Rate) 400Gb/s는 명목 50GB/s 한 방향에 해당한다. Quantum-2 QM97XX는 32개의 OSFP 물리 connector에서 64개의 NDR 400Gb/s 논리 port를 제공하는 구성으로 소개된다. 각 NDR port는 4×100Gb/s lane이다. 제품별 cable/port split 및 실제 협상 speed/width를 확인한다. 64×400Gb/s=25.6Tb/s 한 방향 port 합, 양방향 합산 51.2Tb/s라는 공개 정격을 application의 단일 flow bandwidth로 사용하지 않는다.

DAC(Direct Attach Copper, 직접 연결 구리 케이블), AOC(Active Optical Cable, 능동 광케이블), 광 transceiver 및 fiber cable은 전송 거리, loss, 전력, connector 형태와 지원 speed가 다르다. OSFP(Octal Small Form-factor Pluggable)는 connector/form factor이며 protocol이나 논리 port 수와 동일하지 않다.

<br>

## Credit은 왜 switch를 멈추게 하는가

SL(Service Level, 서비스 등급)은 traffic 분류와 연관되고 VL(Virtual Lane, 가상 레인)은 link에서 논리적으로 분리되는 buffer/flow-control 자원이다. SL→VL mapping과 arbitration은 fabric 설정에 따른다. downstream이 buffer 여유를 credit으로 알리고 upstream은 허용량 안에서 전송한다. 충분한 credit이 돌아오지 않으면 물리 link가 정상이어도 송신이 대기한다.

![Credit 고갈과 backpressure](assets/credit-flow.svg)

여러 ingress가 같은 egress를 요구하면 queue가 증가하고 credit 부족이 upstream에 영향을 줄 수 있다. Lossless flow control은 congestion이 없다는 뜻이 아니다. head-of-line blocking, traffic imbalance 및 공유 link 경합은 tail latency를 증가시킨다. PortXmitWait는 전송할 데이터가 있는데 credit 부족 또는 arbitration으로 해당 tick 전체에 전송하지 못한 조건을 기록한다. device 세대별 tick 단위를 확인해야 초 또는 bytes로 환산할 수 있다.

<br>

## Leaf-spine, Clos, rail

~~~mermaid
flowchart TD
 H0["Host group A"] --> L0["Leaf A"]
 H1["Host group B"] --> L1["Leaf B"]
 L0 --> S0["Spine 0"]
 L0 --> S1["Spine 1"]
 L1 --> S0
 L1 --> S1
~~~

leaf가 host-facing 16×400Gb/s, uplink 8×400Gb/s라면 단순 cross-leaf oversubscription은 2:1이다. 모든 host가 다른 leaf로 동시에 송신할 때의 cut capacity 제약이다. 같은 leaf 내부 traffic, traffic matrix 및 routing에 따라 결과가 달라진다. Adaptive Routing(적응형 라우팅)은 지원되는 alternate path에 traffic을 분산할 수 있으나 topology의 총 capacity를 늘리지 않는다.

Multi-rail은 여러 독립/분리된 network path를 활용하는 구조다. HCA port 수와 rail 수를 곱하면 무조건 속도가 증가하는 것은 아니다. PCIe uplink, GPU affinity, NCCL channel assignment, remote endpoint 및 switch cut이 함께 제한한다.

SHARP(Scalable Hierarchical Aggregation and Reduction Protocol, 확장 가능한 계층적 집계·축약 프로토콜)는 지원 switch에서 일부 reduction을 수행하는 기술이다. 모든 collective가 switch에서 계산되는 것은 아니며 supported operation, resource, software 설정이 필요하다.

공식: [Quantum-2](https://www.nvidia.com/en-us/networking/quantum2/), [QM97XX hardware](https://networking-docs.nvidia.com/qm97x0hw/introduction), [SM](https://networking-docs.nvidia.com/mlnxosum/3126200lts/subnet-manager), [Port counters](https://networking-docs.nvidia.com/ufmenterpriseum/6210/appendix-supported-port-counters-and-events), [SHARP](https://networking-docs.nvidia.com/sharpum/3140/general-information).
