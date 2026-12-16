# PCIe: 전기 링크에서 장치 주소와 transaction까지

[목차](README.md) · [시스템 패브릭](../../systems/04-topology-and-fabric.md)

<br>

## 버스라는 단어의 의미

PCIe(Peripheral Component Interconnect Express, 고속 주변장치 연결)는 전통적인 공유 병렬 PCI bus와 달리 point-to-point serial links와 switch hierarchy를 사용한다. 논리적 bus 번호는 configuration 및 routing에 쓰이는 식별자다. 같은 bus 번호만으로 물리 link 공유를 확정하지 않는다.

Root Complex는 CPU/memory subsystem과 PCIe hierarchy를 연결한다. Root Port, Switch upstream/downstream port, Endpoint가 tree를 구성한다. BDF(Bus Device Function, 버스·장치·함수)와 domain으로 OS에서 function을 식별한다. PCIe switch도 bridge function으로 보일 수 있다.

~~~mermaid
flowchart TD
 R["Root Complex"] --> P["Root Port"]
 P --> U["Switch upstream port"]
 U --> D0["Downstream port 0"]
 U --> D1["Downstream port 1"]
 D0 --> G["GPU endpoint"]
 D1 --> N["HCA endpoint"]
~~~

<br>

## 프로토콜의 세 계층

| 계층 | 하는 일 |
|---|---|
| Physical (물리) | lane, training, encoding, symbol 전송 |
| Data Link (데이터 링크) | link-local 신뢰성, flow control 및 retry |
| Transaction (트랜잭션) | 주소, read/write 요청, completion 및 routing |

TLP(Transaction Layer Packet, 트랜잭션 계층 패킷)는 memory read/write, configuration request, completion 등의 transaction을 표현한다. PCIe memory write는 일반적으로 posted request로 completion TLP를 기다리지 않는다. Memory read는 non-posted request이며 completion으로 data가 돌아온다. link-local ACK와 application 수준 완료는 다른 의미다.

MPS(Maximum Payload Size, 최대 payload 크기)와 MRRS(Maximum Read Request Size, 최대 읽기 요청 크기)는 packet overhead 및 read request 크기에 영향을 준다. Posted, non-posted, completion용 header/data credits 등은 수신 buffer 공간을 관리한다. credits 부족, tag 부족 또는 completion 지연으로 link에 빈 구간이 생길 수 있다.

<br>

## BAR와 MMIO: CPU가 장치를 어떻게 제어하는가

BAR(Base Address Register, 기준 주소 레지스터)는 PCI function이 요구하는 address aperture의 크기 및 배치와 관련된다. firmware/OS가 PCI resource 범위를 배정한다. MMIO(Memory-Mapped I/O, 메모리 매핑 입출력)는 해당 주소에 대한 CPU 접근을 장치 register 또는 memory aperture의 transaction으로 변환한다. GPU BAR1은 GPU 메모리를 peer/host가 접근할 수 있는 aperture의 하나이며 HBM 전체 용량 또는 전송 속도와 동일하지 않다.

DMA(Direct Memory Access, 직접 메모리 접근)에서는 장치 자체가 transaction을 발생시킨다. CPU가 doorbell register에 작업 알림을 쓰고 HCA가 queue descriptor와 payload를 DMA할 수 있다. 즉 CPU가 제어에 참여하더라도 모든 payload가 CPU register를 통과하는 것은 아니다.

~~~mermaid
flowchart LR
 C["CPU: descriptor + MMIO doorbell"] --> N["HCA DMA engine"]
 N -->|"PCIe Memory Read"| G["GPU aperture / registered region"]
 G -->|"Completion with data"| N
 N --> E["Network transmit"]
~~~

<br>

## 왜 x16과 실제 x8이 다를까

PCIe Gen3~5는 128b/130b encoding을 적용한다. x16 단방향 encoding 이후 상한은 Gen3 15.75, Gen4 31.51, Gen5 63.02 GB/s다. 같은 Gen5 x8은 31.51 GB/s다. Gen6의 64 GT/s는 PAM4, FEC 및 FLIT mode를 사용하므로 128/130을 적용하지 않는다. x16 raw 한 방향은 128 GB/s이며 실제 payload는 이보다 작다.

![PCIe 세대·width의 이상적 상한](assets/pcie-bandwidth.svg)

~~~bash
lspci -Dtv
lspci -Dnn
lspci -s <BDF> -vv
cat /sys/bus/pci/devices/<BDF>/current_link_speed
cat /sys/bus/pci/devices/<BDF>/current_link_width
cat /sys/bus/pci/devices/<BDF>/max_link_speed
cat /sys/bus/pci/devices/<BDF>/max_link_width
~~~

명령의 꺾쇠 표기는 실제 값으로 교체한다. LnkCap은 capability, LnkSta는 현재 상태다. endpoint뿐 아니라 upstream switch port와 root port의 협상 상태를 확인해야 한다. 일부 장치는 idle 상태에서 전력 관리를 위해 speed를 낮출 수 있으므로 지속 부하에서도 읽는다.

공식: [PCIe PHY](https://docs.altera.com/r/docs/683411/current/physical-layer), [PCIe 6.0](https://pcisig.com/pci-express-6.0-specification), [Linux PCI sysfs](https://docs.kernel.org/PCI/sysfs-pci.html), [PCI P2P DMA](https://docs.kernel.org/driver-api/pci/p2pdma.html).
