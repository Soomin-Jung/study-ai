# 가상 메모리와 I/O: CPU와 GPU의 데이터 이동

[목차](README.md) · [NUMA](03-numa.md) · [GPU memory](../hardware/cuda/03-memory-hierarchy.md)

<br>

## 주소가 같다는 것은 물리 메모리가 같다는 뜻인가

Virtual Memory(가상 메모리)는 process에 주소 공간을 제공한다. MMU(Memory Management Unit, 메모리 관리 장치)는 page table(페이지 테이블)을 사용해 가상 주소를 물리 주소로 변환한다. TLB(Translation Lookaside Buffer, 주소 변환 캐시)는 최근 변환을 저장해 page table 접근을 줄인다.

~~~mermaid
flowchart LR
 V["Virtual address"] --> T{"TLB hit?"}
 T -->|Yes| P["Physical address"]
 T -->|No| W["Page table walk"]
 W --> P
 W -. "Mapping absent / protection" .-> F["Page fault handling"]
 F --> W
 P --> M["Cache / DRAM"]
~~~

Page fault(페이지 폴트)는 반드시 오류가 아니다. 정상적인 최초 page 할당, copy-on-write 및 파일 매핑에서도 발생한다. Linux의 major fault는 I/O가 필요한 경우, minor fault는 그렇지 않은 경우에 해당한다. 실제 latency는 별도로 측정한다.

<br>

## Huge page의 원리

가상 4 KiB page로 1 GiB를 매핑하면 262144개 page가 필요하다. 2 MiB page라면 512개다. 큰 page는 TLB reach를 늘리고 page table 규모를 줄일 수 있지만 allocation/compaction 비용, 내부 단편화 및 NUMA placement에 영향을 준다.

Transparent Huge Pages(투명 대형 페이지, THP)는 OS가 조건에 따라 큰 page를 사용할 수 있게 하는 기능이며, HugeTLB는 별도 예약·관리 방식을 사용한다. Arm64 시스템은 kernel configuration에 따라 기본 page size가 4 KiB 또는 64 KiB 등일 수 있다. 고정값을 가정하지 않는다.

~~~bash
getconf PAGESIZE
grep -E 'Huge|AnonHuge|PageTables|MemAvailable' /proc/meminfo
cat /sys/kernel/mm/transparent_hugepage/enabled
~~~

<br>

## 파일에서 GPU까지

모델 checkpoint는 storage에서 읽혀 host page cache 또는 사용자 buffer를 거쳐 GPU에 적재될 수 있다. mmap은 파일을 주소 공간에 매핑하며 실제 읽기 시점과 resident bytes는 접근 패턴에 따라 달라진다. RSS(Resident Set Size, 상주 메모리 크기)는 process의 물리 메모리 점유를 나타내는 지표지만 공유 페이지를 중복 합산할 수 있다. PSS(Proportional Set Size, 비례 상주 크기)는 공유 페이지를 비례 배분한다.

DMA(Direct Memory Access, 직접 메모리 접근)는 장치가 CPU의 반복 복사 명령 없이 메모리로 데이터를 이동할 수 있게 하는 메커니즘이다. Pinned memory(고정 메모리)는 전송에 사용할 host page가 이동·회수되지 않도록 관리한다. CUDA 비동기 host-device 전송의 overlap에 유리할 수 있으나 고정 메모리를 과다 사용하면 OS의 메모리 관리 여유가 줄어든다.

~~~mermaid
flowchart LR
 S["NVMe / filesystem"] --> H["Host memory / page cache"]
 H --> B["Pinned transfer buffer"]
 B --> G["GPU HBM"]
 N["NIC"] --> G
~~~

NIC에서 GPU로 직접 이동하는 GPUDirect RDMA 경로는 GPU·NIC·driver·PCIe topology와 memory registration 조건을 충족해야 한다. 모든 경로가 항상 direct인 것은 아니다.

공식: [Linux THP](https://docs.kernel.org/admin-guide/mm/transhuge.html), [Grace OS settings](https://docs.nvidia.com/dccpu/grace-perf-tuning-guide/os-settings.html), [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/), [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/).
