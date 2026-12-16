# 물리 병목을 찾는 계측 순서

[목차](README.md) · [OS 관측](../../systems/09-observability.md) · [NCCL 관측](../gpu/13-nccl-collectives-observability-labs.md)

측정의 목적은 느린 통신을 하나의 문제로 뭉뚱그리지 않고 물리 링크, PCIe 경로, DMA 등록, 네트워크 fabric, collective 및 소프트웨어 경계로 분리하는 것이다. 아래 명령은 별도 표기 없이 읽기 전용 조회이며 perftest와 NCCL은 실제 traffic을 발생시키므로 격리된 테스트 자원에서 수행한다. 장치명과 주소는 예시다.

<br>

## 1. 장치와 링크 인벤토리

~~~bash
lscpu -e=CPU,NODE,SOCKET,CORE
numactl --hardware
lspci -Dtv
nvidia-smi --query-gpu=index,uuid,pci.bus_id,name --format=csv
nvidia-smi topo -m
ibstat
ibv_devinfo
rdma link
~~~

GPU의 PCI BDF, HCA의 PCI BDF, IB device와 port, switch port를 대응시킨다. IB device명 mlx5_0은 물리 slot이나 GPU0과 고정된 관계가 아니다. HCA가 여러 port를 노출할 수 있다.

~~~bash
for d in /sys/class/infiniband/*; do
  printf '%s ' "$(basename "$d")"
  readlink -f "$d/device"
  cat "$d/device/numa_node"
done
~~~

numa_node가 -1이면 node locality를 알 수 없거나 해당하지 않는 값일 수 있다. node0으로 간주하지 않는다. PCIe endpoint와 그 upstream port 모두에서 LnkSta, LnkCap, current_link_width, current_link_speed를 확인한다. x16 capability라도 x8 협상이면 상한이 달라진다. AER counter는 두 link partner 및 root port에서 관찰한다.

<br>

## 2. 물리 링크와 스위치 포트

~~~bash
# 호스트의 특정 IB port
cat /sys/class/infiniband/mlx5_0/ports/1/state
cat /sys/class/infiniband/mlx5_0/ports/1/phys_state
cat /sys/class/infiniband/mlx5_0/ports/1/rate

# fabric 관리 권한 및 도구가 존재하는 경우
ibnetdiscover
iblinkinfo
ibdiagnet
perfquery -x <LID> <PORT>
# 설치된 MFT와 지원 장치의 문법 확인
mlxlink -d <MST_DEVICE> -p <PORT>
~~~

Physical state LinkUp은 신호 링크가 올라왔다는 뜻이다. Logical state Active는 subnet 동작 조건을 충족한 상태다. Active라도 예상 speed/width인지, cable·optic이 지원 범위인지, 모든 rail이 정상인지는 별도다.

| 증거 | 읽는 방법 |
|---|---|
| SymbolErrorCounter, 물리 BER/FEC | signal integrity, cable, transceiver, port의 문제 후보 |
| LinkErrorRecoveryCounter / LinkDownedCounter | link recovery 및 down 발생 |
| PortRcvErrors | 수신 오류 계열, 세부 counter 확인 |
| PortXmitDiscards | packet discard 원인 조사 |
| PortXmitWait | 보낼 데이터가 있는데 credit 또는 arbitration 때문에 대기 |
| PortXmitData / PortRcvData | 해당 port가 이동시킨 data의 누적량 |
| PCIe AER | endpoint 또는 link partner가 보고한 PCIe 오류 |

누적 counter 하나가 0이 아니라고 현재 장애라고 단정하지 않는다. t0/t1을 같은 scope로 채집해 Δcounter를 측정하고, reset/rollover 여부를 확인한다. 표준 IB PMA의 PortXmitData/PortRcvData 계열은 일반적으로 4-octet 단위이므로 raw counter라면 4×Δ/Δt로 byte/s를 계산한다. exporter가 이미 bytes 또는 rate로 변환했으면 중복 환산하지 않는다. PortXmitWait의 tick 길이는 hardware별 정의를 확인한다. XmitWait가 증가한 port와 downstream port의 utilization, 오류 및 traffic matrix를 함께 본다.

mlxlink의 pre-FEC BER, post-FEC 오류, corrected/uncorrected 수치는 같은 값이 아니다. FEC가 오류를 수정 중이라는 사실과 실제 packet loss를 구별한다. 카운터를 임의로 clear하지 않는다.

<br>

## 3. 한 가지 경로씩 대역폭을 측정한다

| 테스트 | 분리하려는 구간 | 다른 조건 |
|---|---|---|
| Host memory bandwidth | CPU/DRAM/NUMA | local/remote, thread placement |
| CUDA H2D/D2H | CPU buffer↔GPU | pinned/pageable, direction |
| GPU P2P | GPU↔GPU | topology, P2P capability |
| Host-memory RDMA | HCA↔fabric↔HCA 및 host DMA | port, message size, QP 수 |
| GPU-memory RDMA | 위 경로 + GPU memory registration 및 P2P DMA | GPU-HCA affinity, read/write 방향 |
| NCCL collective | 위 경로 + collective algorithm과 ranks | message size, channels, operation |

Host RDMA는 먼저 CUDA 옵션 없이 측정한다. 아래는 native IB의 격리된 실험에서 양쪽 adapter가 mlx5_0 port 1이라는 가상 예다. 각 서버의 실제 device/port를 선택하고 두 쪽의 옵션 및 perftest 버전을 맞춘다. 상대 IP는 connection setup에 사용되는 접근 가능한 주소다.

~~~bash
# server
ib_write_bw -d mlx5_0 -i 1 -s 1048576 -D 10 --report_gbits
# client
ib_write_bw -d mlx5_0 -i 1 -s 1048576 -D 10 --report_gbits <SERVER_IP>
~~~

GPU-memory 실험은 두 endpoint에서 GPU buffer를 선택한다. perftest가 CUDA 지원으로 빌드되었고 해당 GPU/HCA가 지원되어야 한다.

~~~bash
# server
ib_write_bw -d mlx5_0 -i 1 -s 1048576 -D 10 --report_gbits --use_cuda=0
# client
ib_write_bw -d mlx5_0 -i 1 -s 1048576 -D 10 --report_gbits --use_cuda=0 <SERVER_IP>
~~~

지원되는 DMA-BUF 환경에서는 설치된 perftest의 --help를 확인한 뒤 --use_cuda=0 --use_cuda_dmabuf 조합을 고려한다. GDR을 사용했다는 가정은 registration 성공 및 테스트 출력과 runtime log로 확인한다. 동일한 테스트를 ib_read_bw, 작은 message의 latency test, 역방향 client/server, GPU-HCA pair 변경, rail 변경으로 분리한다. 한 번에 모든 node pair를 동시에 시험하면 fabric congestion과 endpoint 문제를 분리하기 어렵다.

<br>

## 4. 결과의 원인 후보

| 측정 결과 | 다음 확인 |
|---|---|
| Host RDMA도 느리고 특정 port에 오류 증가 | link speed, cable/optic, HCA/switch port, BER/FEC |
| Host RDMA 정상, GPU RDMA 등록 실패 | GPU buffer 지원, peermem/DMA-BUF, driver, PCIe P2P, 주소 격리 |
| Host RDMA 정상, GPU RDMA만 느림 | GPU-HCA topology, negotiated PCIe width/speed, read/write 방향, GDR 사용 여부 |
| 단일 flow 정상, 동시 flow만 느림 | 공유 PCIe uplink, HCA aggregate bandwidth, switch cut, congestion |
| RDMA 정상, NCCL만 느림 | selected transport, rank mapping, collective algorithm, protocol, channels, message size |
| NCCL 정상, PDD/EP만 느림 | 실제 payload size, handoff/queue, token dispatch imbalance, CPU launch |

NCCL의 algbw와 busbw는 정의가 다르다. nccl-tests의 all-reduce에서는 busbw=algbw×2(p-1)/p라는 보정이 적용된다. busbw를 특정 NIC port의 실제 traffic으로 간주하지 않는다. logs의 NET/IB, GDR 표시, topology 및 transport selection을 해당 버전에서 확인한다. NET/Socket은 RDMA와 구분한다.

<br>

## 5. 변경 전후 기록

BIOS/firmware 설정을 변경하는 경우 승인된 maintenance에서 기존 값을 기록하고 한 가지 변수만 변경한다. PCIe speed/width, GPU-HCA topology, GDR registration 여부, port/AER counter delta, host RDMA, GPU RDMA, collective와 최종 요청 SLO를 같은 조건으로 재측정한다. 재부팅 후 device index와 BDF mapping을 다시 확보한다. driver나 firmware가 동시에 바뀌면 원인 귀속이 어려워진다.

공식: [NCCL GPU troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html), [NCCL networking troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/networking_troubleshooting.html), [Linux AER](https://docs.kernel.org/PCI/pcieaer-howto.html), [MFT mlxlink](https://networking-docs.nvidia.com/mftswum/4.38.0/mlxlink-utility), [IB counters](https://networking-docs.nvidia.com/ibdiagnetutilityum/2230/port-counters), [perftest](https://github.com/linux-rdma/perftest), [nccl-tests performance](https://github.com/NVIDIA/nccl-tests/blob/master/doc/PERFORMANCE.md).
