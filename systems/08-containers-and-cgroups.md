# 컨테이너와 자원 격리: cgroup, NUMA, Kubernetes

[목차](README.md) · [Linux scheduler](05-linux-execution.md) · [NUMA](03-numa.md)

<br>

## 컨테이너는 별도 kernel을 실행하는가

일반 Linux container는 host kernel을 공유하고 namespace(네임스페이스)로 process, mount, network 등의 가시성을 분리한다. Control Group(제어 그룹, cgroup)은 CPU, memory, I/O 등의 자원 제약 및 계측에 사용된다. VM(Virtual Machine, 가상 머신)은 일반적으로 자체 guest kernel을 실행하는 다른 격리 모델이다.

~~~mermaid
flowchart TD
 P["Pod / container processes"] --> C["cgroup CPU and memory controls"]
 P --> N["Namespaces: PID / network / mount"]
 C --> K["Host Linux kernel"]
 N --> K
 K --> D["CPU / DRAM / GPU devices / NIC"]
~~~

GPU device plugin은 GPU 자원 할당에 관여한다. 일반적인 CPU/memory cgroup 제한이 GPU HBM을 같은 방식으로 제한하는 것은 아니다. GPU의 MIG(Multi-Instance GPU, 다중 인스턴스 GPU) 및 GPU partitioning은 별도 메커니즘이다.

<br>

## CPU limit과 cpuset은 무엇이 다른가

cgroup v2의 cpu.max는 quota와 period를 마이크로초로 표현한다. 예를 들어 200000 100000은 period당 총 CPU time 200ms, 평균 2 CPU에 해당하는 quota다. 네 thread가 동시에 실행하면 period 중간에 quota를 소진하고 throttling될 수 있다. 단순히 core 두 개에 고정한다는 뜻은 아니다.

cpuset.cpus.effective는 실행 가능한 CPU, cpuset.mems.effective는 허용 memory node를 나타낸다. CPU와 memory의 배치는 서로 다른 제약이다. CPU quota의 일부가 남아도 단일 스레드가 포화되면 처리율이 제한될 수 있다.

~~~bash
stat -fc %T /sys/fs/cgroup
cat /proc/self/cgroup
cat /sys/fs/cgroup/cpu.max 2>/dev/null
cat /sys/fs/cgroup/cpu.stat 2>/dev/null
cat /sys/fs/cgroup/cpuset.cpus.effective 2>/dev/null
cat /sys/fs/cgroup/cpuset.mems.effective 2>/dev/null
cat /sys/fs/cgroup/memory.events 2>/dev/null
~~~

위 예는 현재 cgroup이 mount root에 노출되는 환경을 가정한다. host에서는 /proc/PID/cgroup과 mountinfo를 이용해 해당 cgroup 경로를 확인한다. cgroup v1은 파일과 hierarchy가 다르다. cpu.stat의 nr_throttled와 throttled_usec는 기간별 누적 차이 및 실제 latency와 연결한다.

<br>

## Kubernetes의 topology 관리

CPU Manager의 static 정책은 일반적인 Guaranteed Pod의 정수 CPU 요청에 exclusive logical CPU를 배정할 수 있다. Topology Manager는 CPU·device·memory manager의 locality hint를 결합해 node 내부 admission 결정을 지원한다. Memory Manager는 지원 정책에서 메모리 및 hugepage NUMA 배치를 관리한다.

| 구성 | 역할 |
|---|---|
| Kubernetes scheduler | Pod가 실행할 cluster node 선택 |
| CPU Manager | CPU 배정/친화도 |
| Device Manager | device plugin 기반 GPU 등 할당 |
| Topology Manager | NUMA hint 조정 |
| Memory Manager | NUMA memory 배치 |

single-numa-node 정책은 locality 제약을 강화하므로 대형 GPU group 또는 여러 socket 자원이 필요한 Pod의 admission에 실패할 수 있다. best-effort, restricted 등의 정책 차이와 실제 GPU device plugin이 제공하는 hint를 확인한다. CPU exclusive allocation과 host daemon/interrupt의 경쟁 제거는 같은 의미가 아니다.

multi-architecture image는 OCI manifest index에서 플랫폼별 image를 제공할 수 있다. Linux/amd64와 Linux/arm64의 native dependency를 각각 검증한다. 컨테이너 안의 OS 배포판과 host kernel 버전은 별개의 호환성 축이다.

공식: [Linux cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), [Kubernetes resource managers](https://kubernetes.io/docs/concepts/resource-management/resource-managers/), [Topology Manager](https://kubernetes.io/docs/tasks/administer-cluster/topology-manager/), [CPU Manager](https://kubernetes.io/docs/tasks/administer-cluster/cpu-management-policies/), [Memory Manager](https://kubernetes.io/docs/tasks/administer-cluster/memory-manager/).
