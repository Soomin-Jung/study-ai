# CPU 아키텍처: Intel과 Arm은 무엇이 다른가

[목차](README.md) · [다음: CPU와 메모리](02-cpu-memory.md)

<br>

## 제조사와 명령어 집합은 다른 분류다

CPU(Central Processing Unit, 중앙처리장치)는 명령을 실행한다. ISA(Instruction Set Architecture, 명령어 집합 아키텍처)는 소프트웨어와 CPU 사이의 계약으로 명령어, 레지스터, 메모리 모델 등을 정의한다. Microarchitecture(마이크로아키텍처)는 그 계약을 실제 회로로 구현하는 방식이다.

| CPU 제품 계열 | 대표 ISA | 구현 예시 |
|---|---|---|
| Intel Xeon | x86-64 | Intel 서버 core |
| AMD EPYC | x86-64 | AMD Zen 계열 |
| NVIDIA Grace | Arm64/AArch64 | Arm Neoverse V2 기반 |
| AWS Graviton | Arm64/AArch64 | 세대별 Arm 서버 core |

x86-64의 Linux 이름은 x86_64, 컨테이너 플랫폼 이름은 amd64인 경우가 많다. AMD CPU에서만 amd64 프로그램이 실행된다는 뜻이 아니다. Arm64는 AArch64라고도 부른다.

CISC(Complex Instruction Set Computer, 복합 명령어 집합 컴퓨터)와 RISC(Reduced Instruction Set Computer, 축소 명령어 집합 컴퓨터)는 ISA의 역사적 분류다. 현대 CPU는 내부 명령 분해, out-of-order execution(비순차 실행), branch prediction(분기 예측) 등 다양한 구현을 사용한다. RISC라는 이유만으로 더 빠르거나 효율적이라는 결론은 성립하지 않는다.

<br>

## SIMD와 CPU의 연산

SIMD(Single Instruction, Multiple Data, 단일 명령 다중 데이터)는 여러 값에 같은 연산을 적용한다. 128bit 벡터는 FP32 값 네 개, 512bit 벡터는 16개를 담을 수 있다. 실제 처리량은 명령어 발행 수, execution unit, memory bandwidth, clock에 의해 달라진다.

| 계열 | 대표 확장 |
|---|---|
| x86-64 | SSE, AVX2, AVX-512, 일부 CPU의 AMX |
| Arm64 | Advanced SIMD(NEON), 선택적 SVE/SVE2, 일부 CPU의 SME |

AVX(Advanced Vector Extensions, 고급 벡터 확장), AMX(Advanced Matrix Extensions, 고급 행렬 확장), SVE(Scalable Vector Extension, 확장 가능 벡터 확장), SME(Scalable Matrix Extension, 확장 가능 행렬 확장)은 모델별 지원 조건이 다르다. SVE의 벡터 길이와 하드웨어 구현도 CPU마다 다르다. Grace Neoverse V2의 SVE2 지원을 모든 Arm CPU에 일반화하지 않는다.

<br>

## GPU 추론에서 CPU가 수행하는 일

tokenizer, HTTP parsing, JSON, sampling 일부, scheduler, Python/C++ runtime, CUDA launch, 네트워크 처리, memory allocation, KV transfer control 등이 CPU에 의존한다. GPU의 Tensor Core 연산이 동일해도 host 작업의 처리율과 지연이 다를 수 있다. 비교 시 single-thread latency, memory bandwidth, NUMA, 코어당 실행 성능, 전체 core 수를 따로 본다.

<br>

## 호환성의 경계

ABI(Application Binary Interface, 응용 프로그램 이진 인터페이스)는 호출 규약, 데이터 표현 및 binary 호환성의 계약이다. x86-64 ELF binary는 일반적인 Arm64 Linux에서 그대로 실행할 수 없다. container image, Python wheel, PyTorch, CUDA host library, custom extension 및 compiler target이 맞아야 한다. GPU kernel의 PTX/SASS 대상은 CPU ISA와 별개지만 host binary와 GPU architecture 지원은 모두 필요하다.

~~~bash
uname -m
lscpu
file "$(command -v python3)"
getconf LONG_BIT
~~~

실제 성능을 비교할 때 GPU와 모델, dtype, scheduler, CPU resource budget 및 workload를 고정한다. 제조사와 ISA만으로 성능 우위를 판단하지 않는다.

공식: [Intel 개발자 매뉴얼](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html), [Arm A-profile architecture](https://developer.arm.com/Architectures/A-Profile%20Architecture), [Grace CPU architecture](https://developer.nvidia.com/blog/nvidia-grace-cpu-superchip-architecture-in-depth), [Grace tuning guide](https://docs.nvidia.com/dccpu/grace-perf-tuning-guide/).
