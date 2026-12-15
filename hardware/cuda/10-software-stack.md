# CUDA, Triton, PyTorch와 vLLM

[목차](README.md) · [추론 엔진](../../inference/README.md)

<br>

## 한 줄의 모델 코드 아래에는 무엇이 있는가

~~~mermaid
flowchart TD
 V["vLLM scheduler / model runner"] --> P["PyTorch tensor operators"]
 P --> K["Library kernels: cuBLAS / cuDNN / CUTLASS"]
 P --> T["Custom CUDA / Triton / compiled graph"]
 K --> R["CUDA runtime / driver"]
 T --> R
 R --> G["GPU SMs and memory"]
~~~

PyTorch는 tensor 연산의 사용자 인터페이스와 dispatch를 제공한다. 연산에 따라 라이브러리 kernel을 부르거나 직접 구현한 CUDA kernel을 실행한다. Triton은 GPU kernel을 작성하고 컴파일하는 프로그래밍 언어·컴파일러이며, CUDA C++와 동일한 작성 방식은 아니다. vLLM은 요청 스케줄링, 메모리 관리, model execution을 오케스트레이션하고 여러 최적화 backend를 사용한다.

<br>

## 소스 코드에서 찾아볼 경계

모델에서 tensor shape와 dtype이 어떻게 정의되는지 먼저 찾는다. 다음으로 attention backend, quantization backend, custom operator 또는 graph compilation에서 어떤 kernel이 선택되는지 확인한다. 마지막으로 GPU trace의 kernel 이름, 실제 실행시간, memory traffic을 연결한다.

같은 모델이라도 GPU architecture, dtype, batch shape, context length, engine version에 따라 다른 kernel을 선택할 수 있다. 소스 코드의 기본 경로만 보고 실측 경로를 확정하지 않는다.

원전: [PyTorch CUDA semantics](https://docs.pytorch.org/docs/stable/notes/cuda.html), [Triton](https://triton-lang.org/main/index.html), [vLLM](https://docs.vllm.ai/).
