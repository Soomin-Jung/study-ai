# Linux 실행 모델: 프로세스, 스레드와 스케줄링

[목차](README.md) · [CPU와 NUMA](03-numa.md)

<br>

## User space와 kernel space

Process(프로세스)는 주소 공간과 자원 소유의 단위, Thread(스레드)는 실행 흐름이다. Linux는 각 thread를 scheduling 가능한 task로 다룬다. User space는 일반 프로그램, kernel space는 권한 있는 OS 코드가 실행되는 영역이다. System call(시스템 호출)은 프로그램이 파일, socket, 가상 메모리 등 kernel 서비스를 요청하는 경계다.

~~~mermaid
flowchart LR
 A["API worker / tokenizer"] --> B["User-space library"]
 B --> C["System call / driver ioctl"]
 C --> D["Linux kernel"]
 D --> E["Device driver"]
 E --> F["GPU / NIC / storage"]
~~~

비동기 I/O는 thread가 작업 완료를 기다리며 계속 점유하지 않도록 돕는다. 그러나 async 함수 내부의 CPU-bound 계산이나 동기 호출은 event loop를 차단할 수 있다. Python GIL(Global Interpreter Lock, 전역 인터프리터 잠금)은 구현·버전·빌드에 따라 동작이 다르고 C/C++ 확장 및 별도 process의 병렬성과 구분한다.

<br>

## Scheduler가 정하는 것

Linux scheduler는 runnable task를 logical CPU에 배치한다. 실행 가능 task가 CPU 수보다 많으면 run queue에 대기가 생긴다. Context switch(문맥 교환)는 실행 주체가 바뀌는 과정으로 register 상태 전환 및 cache locality에 비용이 생길 수 있다. CPU affinity는 실행 가능한 CPU 범위를 좁힌다.

CPU 사용률 평균이 낮더라도 하나의 worker thread가 포화될 수 있다. 예: 32 logical CPU의 호스트에서 한 CPU만 100% 바쁘면 전체 평균은 약 3.125%다. 프로세스 기준 top의 CPU% 표기는 설정에 따라 한 CPU 기준 또는 전체 기준일 수 있다.

<br>

## Interrupt와 네트워크

Interrupt(인터럽트)는 장치나 timer가 CPU에 처리를 알리는 메커니즘이다. NIC의 receive queue, IRQ affinity, RSS(Receive Side Scaling, 수신 측 확장), softirq(소프트 인터럽트) 처리 위치는 네트워크 latency와 CPU 사용량에 영향을 줄 수 있다. 모든 IRQ를 추론 worker의 같은 core에 몰면 경쟁할 수 있다. 무조건 IRQ를 끄거나 core를 격리하는 것은 올바른 일반 해법이 아니다.

~~~bash
ps -eLo pid,tid,psr,stat,pcpu,comm
pidstat -t -p "$PID" 1
mpstat -P ALL 1
cat /proc/interrupts
cat /proc/softirqs
taskset -pc "$PID"
~~~

S는 대기, R은 runnable/running, D는 흔히 uninterruptible sleep을 나타낸다. D 상태 하나만으로 디스크 장애를 확정하지 않는다. CPU busy, run queue, context switch, I/O wait 및 trace를 함께 본다.

공식: [Linux scheduler](https://docs.kernel.org/scheduler/index.html), [IRQ affinity](https://docs.kernel.org/core-api/irq/irq-affinity.html), [network scaling](https://docs.kernel.org/networking/scaling.html).
