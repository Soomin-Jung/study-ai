# 시스템 메트릭과 관측: CPU가 놀아도 느릴 수 있는 이유

[목차](README.md) · [배포 메트릭](../deployment/fundamentals/09-metrics.md) · [GPU profiling](../hardware/cuda/09-profiling.md)

<br>

## 지표의 계측 경계를 이해한다

| 계층 | 도구 / 메트릭 | 의미 |
|---|---|---|
| CPU | mpstat, pidstat, top -H | core/thread별 busy, 실행 위치 |
| Scheduler | vmstat r, context switches | runnable task, 스케줄링 경쟁 |
| Process | /proc/PID/status, smaps_rollup | affinity, RSS/PSS, memory |
| NUMA | numastat, numa_maps | page 분포, NUMA allocation 통계 |
| Memory | free, /proc/meminfo, vmstat | available, fault, reclaim, swap |
| I/O | iostat -xz, pidstat -d | 장치 요청/지연/처리율 |
| Pressure | /proc/pressure, cgroup pressure | CPU/memory/I/O 자원 대기로 인한 stall |
| Cgroup | cpu.stat, memory.events | CPU throttling, memory pressure/OOM |
| GPU/NIC | nvidia-smi topo, ibstat, rdma link | 물리 경로와 장치 상태 |

PSI(Pressure Stall Information, 자원 대기 압력 정보)는 task가 필요한 자원을 얻지 못해 진행하지 못하는 시간을 관측한다. some은 적어도 일부 task가 stall된 시간, full은 해당 scope의 non-idle task가 모두 stall된 시간과 관련된다. 시스템 전체 CPU full은 의미 및 노출 특성이 다르므로 해당 kernel 문서를 확인한다.

<br>

## OS 지표와 inference 지표 연결

| 현상 | 가설 | 추가 증거 |
|---|---|---|
| GPU idle gap, 한 thread CPU 포화 | host launch/dispatch | thread profile, Nsight Systems |
| CPU 평균 낮음, queue 급증 | I/O wait, lock, throttling, 단일 worker | PSI, cpu.stat, thread state, trace |
| host memory 여유 있는데 지연 증가 | NUMA remote traffic 또는 reclaim | numa_maps, node별 여유, hardware counter |
| H2D/D2H 또는 RDMA 느림 | topology/locality/PCIe link | BDF, link width/speed, isolated bandwidth |
| rank 일부만 늦음 | CPU binding, network IRQ, fabric skew | rank별 affinity, NCCL timing |
| process 종료 | OOM, signal, GPU error 등 | memory.events, kernel log, exit code |

H2D/D2H(Host-to-Device/Device-to-Host, 호스트-장치 간 전송)는 CPU/GPU memory 이동 방향이다. 원인을 단정하기 전에 동일한 workload와 GPU 설정에서 host 변수만 바꾸는 비교 실험을 한다.

<br>

## 읽기 전용 관측 명령

~~~bash
uptime
vmstat 1 5
mpstat -P ALL 1 5
pidstat -t -p "$PID" 1 5
iostat -xz 1 5
cat /proc/pressure/{cpu,memory,io}
numastat -p "$PID"
nvidia-smi topo -m
rdma link
~~~

일부 명령은 sysstat, numactl, rdma-core 패키지가 필요하다. perf stat의 cycles, instructions, cache-misses 등은 PMU(Performance Monitoring Unit, 성능 계측 장치) 기반이며 권한, CPU ISA, event 지원에 따라 비교 가능성이 달라진다. 직접적인 remote traffic을 확인하려면 하드웨어별 memory controller/interconnect event가 필요할 수 있다.

<br>

## Prometheus를 사용할 때

node_exporter의 node_cpu_seconds_total은 CPU mode별 누적 시간이며 rate를 사용한다. container_cpu_cfs_throttled_periods_total과 container_cpu_cfs_periods_total이 실제 노출될 때 동일 label scope에서 증가율 비율을 구하면 throttling이 발생한 period의 비율을 추정할 수 있다. 이는 손실된 CPU 시간 비율 또는 요청 latency 비율과 동일하지 않다.

~~~promql
100 * (1 - avg by (instance) (
  rate(node_cpu_seconds_total{mode="idle"}[5m])
))
~~~

이는 idle이 아닌 시간의 비율이다. iowait, steal 등을 실제 compute busy로 해석하지 않는다. 전체 CPU 평균만이 아니라 cpu label별 분포를 살핀다. 수집기는 kernel 버전과 exporter 설정에 따라 필드가 다르다.

공식: [Linux PSI](https://docs.kernel.org/accounting/psi.html), [cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), [node_exporter](https://github.com/prometheus/node_exporter), [NVIDIA NCCL performance tuning](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/performance_and_tuning.html).
