# 모델 데이터 타입과 양자화

[개론](README.md) · [GPU 수치 정밀도](../../hardware/gpu/05-numerical-precision-and-tensor-cores.md)

<br>

## 하나의 모델에도 여러 dtype이 있다

| 항목 | 물리적 역할 |
|---|---|
| Weight dtype | parameter 저장 |
| Activation dtype | layer 입력·중간 결과 |
| Compute / accumulator dtype | 곱셈·합산 실행 정밀도 |
| KV cache dtype | 이전 context의 상태 |

W4A16은 4bit weight와 16bit activation scheme이다. 실제 곱셈 및 accumulation 형식이나 KV dtype까지 알려주지는 않는다.

<br>

## 부동소수점의 구조

Floating Point(부동소수점)는 정상수를 개념적으로 (-1)^sign × 2^(exponent-bias) × (1+fraction)으로 표현한다. 지수 비트는 범위, fraction 비트는 값의 표현 간격에 영향을 준다.

| 형식 | 부호/지수/fraction | raw bytes |
|---|---|---:|
| FP32 | 1/8/23 | 4 |
| FP16 | 1/5/10 | 2 |
| BF16 (Brain Floating Point) | 1/8/7 | 2 |
| FP8 E4M3 | 1/4/3 | 1 |
| FP8 E5M2 | 1/5/2 | 1 |
| FP4 E2M1 | 1/2/1 | 0.5 |
| INT8 / INT4 | 정수 code | 1 / 0.5 |

특수값, subnormal 및 표현 범위는 형식 변형에 따라 달라진다. BF16은 FP16보다 지수 범위가 넓지만 fraction 비트가 적다.

<br>

## 양자화는 왜 scale을 사용하나

Quantization(양자화)은 고정밀 값을 제한된 code로 표현한다. 단순 대칭 정수 양자화에서 s>0은 scale, Q는 최대 정수다.

~~~math
q=\mathrm{clip}(\mathrm{round}(x/s),-Q,Q),\qquad \hat x=sq
~~~

clipping되지 않으면 최근접 반올림 오차는 최대 s/2다. 범위를 넓히면 clipping은 줄지만 표현 간격이 커진다. 큰 outlier 하나가 scale을 정하면 작은 값이 구분되지 않을 수 있다.

![양자화의 계단형 복원](assets/quantization.svg)

per-tensor, per-channel, per-group, per-token은 scale 공유 축이 다르다. 작은 그룹은 분포에 더 잘 맞지만 metadata와 kernel 비용이 증가한다. NVFP4와 MXFP4는 block scaling을 사용하는 서로 다른 형식이다. 예를 들어 16개의 4bit 값에 1byte scale 하나를 더하면 0.5625 B/element이며 global scale과 padding은 제외한 값이다.

<br>

## 알고리즘, 저장 형식, 실행 커널

| 계열 | 핵심 |
|---|---|
| GPTQ | calibration과 근사 2차 정보로 weight 오차 보정 |
| AWQ (Activation-aware Weight Quantization, 활성값 인식 가중치 양자화) | 중요한 activation channel 고려 |
| SmoothQuant | activation/weight 사이 scale 재분배 |
| FP8 W8A8 / NVFP4 W4A4 | weight·activation 수치 scheme |
| Marlin / CUTLASS | 실제 GPU kernel 구현 |

Post-Training Quantization(학습 후 양자화, PTQ)과 Quantization-Aware Training(양자화 인식 학습, QAT)은 학습 과정의 차이다. 70B dense의 이상적 raw weight는 BF16 140 GB, FP8 70 GB, FP4 35 GB다. 실제 메모리는 scale, 다른 dtype tensor, alignment 및 런타임을 포함한다.

정확도는 perplexity뿐 아니라 장문 검색, 다국어, 구조화 출력, tool call과 실제 workload에서 측정한다. 저장 dtype이 작다고 모든 GPU에서 빠른 kernel이 선택되는 것은 아니다.

원전: [GPTQ](https://arxiv.org/abs/2210.17323), [AWQ](https://arxiv.org/abs/2306.00978), [SmoothQuant](https://arxiv.org/abs/2211.10438), [FP8 formats](https://arxiv.org/abs/2209.05433). 구현: [vLLM quantization](https://docs.vllm.ai/en/latest/features/quantization/), [LLM Compressor](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/).
