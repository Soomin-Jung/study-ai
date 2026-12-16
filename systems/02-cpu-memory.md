# CPU의 실행과 메모리 계층

[목차](README.md) · [CPU ISA](01-cpu-isa.md)

<br>

## Socket, core, logical CPU

Socket(소켓)은 CPU 패키지의 물리적 장착 단위로 사용되는 용어다. Core(코어)는 명령을 실행하는 하드웨어 주체다. SMT(Simultaneous Multithreading, 동시 다중 스레딩)는 한 물리 core의 실행 자원을 여러 논리 CPU가 공유하도록 한다. 2 sockets × 32 cores × 2 threads라면 OS에 128 logical CPUs가 보일 수 있다. 이는 예시이며 128개의 독립 물리 core를 의미하지 않는다.

Chiplet, die, cache sharing domain은 socket 내부에도 여러 지역성 영역을 만들 수 있다. 실제 topology는 lscpu와 sysfs로 확인한다.

<br>

## 왜 CPU에도 cache가 존재하는가

~~~mermaid
flowchart TD
 R["Registers"] --> L1["L1: per-core instruction/data cache"]
 L1 --> L2["L2: per-core or shared"]
 L2 --> L3["Last-level cache: sharing domain"]
 L3 --> D["Local DRAM"]
 D --> N["Remote NUMA memory"]
~~~

구성은 가상 예다. 모든 CPU가 동일 L3 구조를 갖지 않는다. Cache line(캐시 라인)은 캐시가 이동·관리하는 데이터 블록이다. 접근할 다음 데이터가 인접하면 spatial locality(공간 지역성), 같은 데이터를 반복 쓰면 temporal locality(시간 지역성)가 높다.

Cache coherence(캐시 일관성)는 여러 cache가 공유 주소를 읽고 쓸 때 값의 일관성을 유지하는 메커니즘이다. 서로 다른 스레드가 같은 cache line의 다른 변수를 빈번히 갱신하면 false sharing(거짓 공유) 때문에 line 이동과 무효화가 반복될 수 있다.

<br>

## DRAM과 memory bandwidth

DRAM(Dynamic Random Access Memory, 동적 임의 접근 메모리)은 CPU의 주 메모리를 구성한다. 메모리 channel은 controller가 데이터를 전송하는 경로다. 가령 8개의 64-bit channel이 각각 5600 MT/s를 지원하면 이상적 payload는 8×8 bytes×5.6e9 transfers/s = 358.4 GB/s다. ECC, 실제 DIMM 구성, read/write 효율 및 NUMA를 제외한 이론값이다. MT/s를 MHz나 실측 GB/s와 혼동하지 않는다.

GPU 추론에서 모델 로드, tokenizer, CPU cache offload, pinned buffer, host-to-device 복사는 host memory의 영향을 받는다. CPU utilization이 낮더라도 memory latency나 다른 thread 대기에 의해 CPU가 충분히 일하지 못할 수 있다.

~~~bash
lscpu -e=CPU,CORE,SOCKET,NODE,ONLINE
lscpu -C
cat /sys/devices/system/cpu/cpu0/topology/thread_siblings_list
~~~

[NUMA](03-numa.md) · [GPU memory](../hardware/gpu/03-memory-and-data-movement.md).
