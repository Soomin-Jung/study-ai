# Host와 device: CPU에서 GPU로 일을 보내는 과정

[목차](README.md)

<br>

## Kernel이란 무엇인가

CPU(Central Processing Unit, 중앙처리장치)가 실행하는 프로그램을 host 코드, GPU(Graphics Processing Unit, 그래픽 처리장치)에서 실행하는 프로그램을 device 코드라고 부른다. Kernel(커널)은 GPU의 여러 스레드가 수행할 계산 함수를 의미한다. 운영체제 kernel과 같은 뜻은 아니다.

행렬의 각 원소에 1을 더하는 일처럼 서로 독립적인 계산이 많다면 CPU 한 스레드가 모든 원소를 순회하는 대신 GPU에서 여러 스레드가 서로 다른 원소를 처리할 수 있다.

~~~mermaid
sequenceDiagram
 participant CPU as CPU host
 participant D as CUDA driver/runtime
 participant GPU as GPU device
 CPU->>D: Allocate device memory
 CPU->>D: Copy input or use existing device tensor
 CPU->>D: Submit kernel and grid configuration
 D->>GPU: Dispatch work
 GPU->>GPU: Run blocks and read/write memory
 GPU-->>D: Completion
 D-->>CPU: Event or synchronization
~~~

<br>

## 한 번에 하나의 원소를 담당하는 커널

~~~cpp
__global__ void add(const float* a, const float* b, float* c, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n) c[i] = a[i] + b[i];
}
// host-side launch, assuming pointers address device memory:
add<<<(n+255)/256, 256>>>(a,b,c,n);
~~~

각 스레드가 계산할 index i를 정하는 식이다. n=1000이면 4개 block×256개 thread=1024개를 실행하도록 요청하고, 마지막 24개 스레드는 조건문으로 범위 밖 접근을 피한다.

CUDA kernel launch는 보통 host에 대해 비동기다. CPU 코드에서 호출 함수가 반환된 시점과 GPU 계산이 끝난 시점이 다르다. 정확한 latency는 [stream과 event](07-asynchronous-execution.md)로 측정한다.

원전: [CUDA Programming Model](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html).
