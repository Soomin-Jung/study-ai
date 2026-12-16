# Kernel, driver, CUDA와 호환성

[목차](README.md) · [CPU ISA](01-cpu-isa.md) · [CUDA stack](../hardware/cuda/10-software-stack.md)

<br>

## 소프트웨어 계층을 구분한다

~~~mermaid
flowchart TD
 A["vLLM / PyTorch / NCCL"] --> B["CUDA runtime / user-space libraries"]
 B --> C["CUDA driver API: libcuda"]
 C --> D["NVIDIA kernel modules"]
 D --> E["Linux kernel and device"]
 D --> F["GPU firmware and hardware"]
 G["RDMA verbs / NIC libraries"] --> H["NIC kernel driver"]
 H --> E
~~~

Linux kernel은 장치, 메모리, 스케줄링을 관리한다. Kernel module(커널 모듈)은 kernel에 기능을 제공하며 해당 kernel 및 module ABI와 호환되어야 한다. CUDA Toolkit은 compiler, 개발용 라이브러리 및 도구의 집합이다. NVIDIA driver는 GPU와 사용자 프로그램 사이의 실행 계층을 제공한다.

nvidia-smi의 CUDA Version은 driver가 지원하는 CUDA 수준을 나타내며 설치된 Toolkit 버전이나 PyTorch가 빌드된 CUDA 버전이 아니다. CUDA의 backward, minor-version, forward compatibility는 지원 조건이 서로 다르다. 버전 숫자 하나만 보고 실행 가능 여부를 판단하지 않는다.

~~~bash
uname -r
uname -m
nvidia-smi
modinfo nvidia
command -v nvcc && nvcc --version
python3 -c 'import torch; print(torch.__version__, torch.version.cuda)'
~~~

명령의 존재 및 권한은 환경에 따라 다르다. RHEL 계열은 kernel backport를 포함할 수 있으므로 upstream kernel 버전 문자열만으로 기능 유무를 단정하지 않는다.

<br>

## PCIe 주소와 장치 식별

BDF(Bus Device Function, 버스·장치·함수)는 PCI 장치의 주소다. vendor/device ID는 장치 계열을 식별하며 subsystem ID, board 정보 및 product name과 구분된다. GPU 이름, PCI ID, UUID 및 물리 slot을 함께 확인하면 컨테이너 GPU 재정렬이나 재부팅 후의 index 변화에 덜 의존한다.

~~~bash
lspci -Dnn
nvidia-smi --query-gpu=index,uuid,pci.bus_id,name --format=csv
lsmod | grep -E 'nvidia|mlx5|ib_core'
~~~

<br>

## IOMMU와 ACS, GDR 경로

IOMMU(Input-Output Memory Management Unit, 입출력 메모리 관리 장치)는 장치 DMA 주소를 변환하고 접근 범위를 격리하는 기능이다. ACS(Access Control Services, 접근 제어 서비스)는 PCIe peer traffic의 routing 및 isolation을 제어하는 기능군이다. 특정 bare-metal GPUDirect RDMA 구성에서는 주소 변환이나 ACS redirect가 P2P(피어 간 직접 접근)의 호환성 및 경로에 영향을 준다.

NVIDIA의 GPUDirect RDMA 문서는 PCIe 주소 변환 조건 및 topology 제약을 설명한다. NIC driver, RDMA core, DMA-BUF 또는 nvidia-peermem 등 memory registration 경로는 GPU/driver/kernel 조합에 따라 달라진다. OFED(OpenFabrics Enterprise Distribution, RDMA 소프트웨어 배포판)와 배포판 내장 RDMA stack을 구별한다.

IOMMU 또는 ACS 변경은 DMA isolation 및 가상화 보안에 영향을 줄 수 있으므로 이 교재에서는 무조건 비활성화하라는 처방을 하지 않는다. 공식 플랫폼 지원 조건, 운영 보안 정책, isolated test 및 실제 경로 확인을 우선한다.

공식: [CUDA compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/), [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/), [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/), [NCCL GPU troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html).

[BIOS 및 PCIe 제어](../hardware/interconnect/03-firmware-and-pcie-control.md) · [HCA와 GDRDMA](../hardware/interconnect/05-hca-and-gdrdma.md).
