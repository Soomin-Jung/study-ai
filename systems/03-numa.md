# NUMA: 메모리는 왜 어디에 할당하느냐가 중요한가

[목차](README.md) · [CPU 메모리](02-cpu-memory.md) · [패브릭](04-topology-and-fabric.md)

<br>

## UMA와 NUMA

UMA(Uniform Memory Access, 균일 메모리 접근)는 프로세서가 메모리를 비교적 균일한 비용으로 접근하는 모델이다. NUMA(Non-Uniform Memory Access, 비균일 메모리 접근)는 CPU와 메모리의 물리적 위치에 따라 접근 비용이 달라진다. Linux NUMA node는 자원 지역성 단위다. socket 하나가 node 하나라는 보장은 없으며 CPU가 없는 memory-only node도 가능하다.

![가상 dual-socket NUMA 구조](assets/numa.svg)

예: node0의 CPU는 local DRAM0에 접근하거나 socket interconnect를 거쳐 DRAM1에 접근할 수 있다. remote access는 추가 경로와 경쟁을 발생시킨다. 숫자 0/1은 OS가 부여한 식별자이며 성능 등급이 아니다.

<br>

## 왜 first touch가 중요한가

가상 주소 공간에 메모리를 예약해도 실제 물리 page는 이후 fault에서 할당될 수 있다. Linux의 기본 local allocation 정책에서는 실제 page 할당 시 실행 중인 CPU에 가까운 node를 선호한다. 이를 first-touch(최초 접근)라고 설명한다. 기존 page, 파일 mapping, hugepage, 메모리 부족 및 automatic NUMA balancing에 따라 다르다.

CPU affinity(실행 CPU 친화도)는 thread가 실행 가능한 CPU를 제한한다. Memory policy(메모리 정책)는 신규 page의 선호/허용 node를 정의한다. CPU affinity만 변경한다고 이미 할당된 모든 메모리가 자동 이동하는 것은 아니다.

<br>

## 수치로 생각하기

가상 시스템의 local 접근 100ns, remote 접근 160ns이고 전체 접근의 25%가 remote라면 단순 가중평균은 0.75×100+0.25×160=115ns다. 이는 독립적인 단일 접근 비용 모델이다. 실제 workload에서는 cache hit, 병렬 접근, memory controller queue와 대역폭이 함께 영향을 미친다. 전체 inference가 15% 느려진다는 의미는 아니다.

<br>

## Linux에서 읽는 방법

~~~bash
lscpu -e=CPU,NODE,SOCKET,CORE
numactl --hardware
cat /sys/devices/system/node/node*/distance
numastat -p "$PID"
grep -E 'Cpus_allowed_list|Mems_allowed_list' /proc/"$PID"/status
head /proc/"$PID"/numa_maps
~~~

distance는 firmware/kernel이 보고하는 상대적 거리이며 ns 실측값이 아니다. numastat -p는 process 메모리의 node별 분포를 보여 주며 매 접근의 remote latency를 직접 측정하지 않는다.

~~~bash
numactl --cpunodebind=0 --membind=0 -- python3 worker.py
numactl --interleave=0,1 -- python3 memory_workload.py
~~~

위 예는 가상 node 번호를 사용한다. membind는 허용 node에 메모리가 부족하면 실패할 수 있다. interleave는 page를 여러 node에 분배해 bandwidth를 활용할 수 있지만 지역성 손해가 생길 수 있다. 운영 환경에서 node 번호와 허용 cpuset, 메모리 여유를 확인하고 비교 실험한다.

공식: [Linux NUMA memory policy](https://docs.kernel.org/admin-guide/mm/numa_memory_policy.html), [cgroup v2 cpuset](https://docs.kernel.org/admin-guide/cgroup-v2.html), [Grace OS settings](https://docs.nvidia.com/dccpu/grace-perf-tuning-guide/os-settings.html).
