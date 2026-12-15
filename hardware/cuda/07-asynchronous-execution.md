# Stream, event와 CUDA Graph

[목차](README.md)

<br>

## 비동기 실행

CUDA stream(스트림)은 GPU 작업의 순서를 표현한다. 일반적으로 같은 stream 내 작업의 의존성이 유지되지만 다른 stream은 조건이 맞으면 겹쳐 실행될 수 있다. 비동기 복사와 kernel의 overlap은 하드웨어 기능, 메모리 종류, 의존성과 실행 자원의 여유에 달려 있다.

~~~mermaid
sequenceDiagram
 participant Host
 participant S1 as Stream 1
 participant S2 as Stream 2
 Host->>S1: Submit kernel A
 Host->>S2: Submit independent transfer B
 S1->>S1: Record event A
 S2->>S2: Wait for event A if needed
 S2->>S2: Run kernel C
~~~

Event(이벤트)는 완료 시점 또는 의존성을 기록한다. CPU wall-clock으로 비동기 kernel 호출 시간만 재면 GPU 실행시간이 아니라 enqueue 시간에 가까울 수 있다. 벤치마크에서는 event 또는 적절한 synchronization을 사용한다.

<br>

## CUDA Graph

작은 연산 kernel을 매 token마다 CPU에서 반복 제출하면 kernel 실행 자체보다 launch 및 프레임워크 overhead가 중요해질 수 있다. CUDA Graph는 반복되는 GPU 작업 그래프를 기록하고 재실행하는 접근으로 제출 비용을 줄인다. 모델의 shape, 메모리 주소, dynamic control flow와 capture 가능 여부가 제약이 된다.

vLLM에서 graph capture 모드와 batch shape 지원은 엔진 버전에 따라 다르다. graph를 켰을 때 필요한 추가 메모리 및 fallback 경로를 함께 확인한다.

[Serving optimization: CUDA graphs](../../deployment/optimization/03-cuda-graphs-and-compilation.md).
