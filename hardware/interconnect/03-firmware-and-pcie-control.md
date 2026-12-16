# BIOS·UEFI와 PCIe 제어: 왜 설정 하나로 경로가 달라지는가

[목차](README.md) · [PCIe transaction](02-pcie-transactions.md) · [Driver](../../systems/07-driver-and-runtime.md)

<br>

## 전원이 켜진 뒤 OS가 장치를 보는 과정

~~~mermaid
flowchart TD
 A["Power / reset / clock"] --> B["Firmware: platform and root port configuration"]
 B --> C["PCIe LTSSM: detect, polling, configuration"]
 C --> D["L0 link / speed and width"]
 D --> E["PCI enumeration / bus numbers / resources"]
 E --> F["ACPI / firmware information"]
 F --> G["Linux PCI core and driver bind"]
 G --> H["CUDA / RDMA application"]
~~~

LTSSM(Link Training and Status State Machine, 링크 훈련 및 상태 상태기계)는 link detection, training, lane 및 speed 협상, recovery 등을 관리한다. 정상 동작 중 L0 상태에서 data가 오갈 수 있다. 실제 초기화 순서와 resource 재배치는 플랫폼마다 다르며 Linux도 PCI enumeration과 resource 할당을 수행할 수 있다.

BIOS/UEFI 설정은 root port의 활성화, lane 연결 및 address window, 전력 관리, DMA isolation 등 hardware가 허용하는 경로에 영향을 준다.

<br>

## 주요 설정을 기능별로 구분한다

| 설정 | 실제로 바꾸는 것 | 관측 또는 위험 |
|---|---|---|
| PCIe generation | link speed 허용/협상 | LnkSta, 오류 및 retraining |
| Bifurcation | root port lane을 여러 link로 분기 | x16→x8/x8 등 board 배선과 일치 필요 |
| Above 4G Decoding | 4GiB 이상 PCI MMIO resource 배정 가능 | 큰 BAR 및 많은 device의 address space |
| Resizable BAR | 지원되는 BAR aperture 크기 선택 | aperture ≠ HBM 속도, platform 지원 필요 |
| ASPM | Active State Power Management, 링크 절전 상태 | wake latency, 전력, firmware 정책 |
| ACS | Access Control Services, P2P redirect/isolation 등 | upstream 경유, 격리 보안 |
| IOMMU/VT-d/AMD-Vi | DMA 주소 변환 및 접근 격리 | translation, passthrough, virtualization |
| NUMA/SNC/NPS | CPU·memory locality domain 구성 | socket 내부 node 구성 변화 |

SNC(Sub-NUMA Clustering, 소켓 내부 NUMA 분할)와 NPS(NUMA Nodes per Socket, 소켓당 NUMA 노드)는 대표 vendor 설정이다. 이름과 의미는 CPU 및 서버 firmware에 따라 달라진다. Above 4G Decoding은 64-bit resource address 배정을 가능하게 하는 설정이지 GPU memory를 자동 추가하는 기능이 아니다.

<br>

## ACS와 IOMMU는 왜 GDRDMA에 영향을 미치는가

ACS는 PCIe port의 peer transaction redirect, source validation 등 여러 제어 비트의 집합이다. 특정 redirect 설정에서 동일 switch 아래의 GPU/HCA traffic도 upstream으로 올라갈 수 있다. IOMMU는 DMA 주소 공간을 관리한다. NVIDIA의 전통 PCIe GPUDirect RDMA 경로는 identity/pass-through 이외의 주소 변환과 호환되지 않을 수 있다. 최근 플랫폼, 가상화, ATS 및 coherent 시스템의 조건은 별도로 확인한다.

![로컬 P2P와 upstream redirect 비교](assets/acs-path.svg)

이는 실제 경로가 달라질 수 있다는 개념도다. 모든 ACS 기능을 켜면 항상 redirect된다는 뜻은 아니다. ACS와 IOMMU를 무조건 끄는 것은 DMA isolation을 약화시킬 수 있다. 운영 환경에서 임의의 setpci register write, BIOS 변경, IOMMU 해제, 강제 link retraining은 하지 않는다. OEM·NVIDIA 지원 매트릭스와 승인된 변경 절차를 따른다.

<br>

## 읽기 전용으로 firmware 효과를 확인한다

~~~bash
lspci -Dtv
sudo lspci -s <BRIDGE_BDF> -vv
cat /proc/cmdline
find /sys/kernel/iommu_groups -maxdepth 2 -type d
dmesg | grep -Ei 'DMAR|IOMMU|AMD-Vi|PCIe Bus Error|AER'
nvidia-smi topo -m
~~~

ACS capability(ACSCap)와 실제 control(ACSCtl)을 구별한다. SrcValid가 보인다는 사실만으로 P2P redirect가 발생했다고 결론 내리지 않는다. IOMMU group 존재 여부만으로 DMA translation 방식도 확정할 수 없다.

AER(Advanced Error Reporting, 고급 오류 보고)은 PCIe 오류 보고 체계다. Correctable 오류는 복구 가능하나 빈번하게 증가하면 link 품질 문제의 단서다. Uncorrectable non-fatal/fatal은 다른 수준의 실패다. 보고 장치가 실제 결함 장치와 같지 않을 수 있어 양쪽 link partner를 확인한다. kernel log 및 sysfs aer_* counter는 측정 전후 차이와 함께 본다.

공식: [NCCL GPU troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html), [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/), [Linux AER](https://docs.kernel.org/PCI/pcieaer-howto.html), [PCI sysfs](https://docs.kernel.org/PCI/sysfs-pci.html).
