# 용량과 비용을 설계하는 법

[개론](README.md) · [메트릭](09-metrics.md)

<br>

## Throughput보다 Goodput을 목표로 한다

Throughput(처리량)은 단위 시간의 처리량이고 Goodput(유효 처리량)은 정해진 조건을 충족한 작업량이다. Service-Level Objective(서비스 수준 목표, SLO)를 TTFT≤2s 및 TPOT≤50ms로 정했다면 두 조건과 성공 여부를 모두 만족한 요청만 goodput에 포함할 수 있다. 이는 설명용 SLO이며 특정 서비스의 추천값이 아니다.

~~~math
G_{\rm req}=\frac{\#\{\text{successful requests meeting all SLOs}\}}{\text{measurement seconds}}
~~~

요청 기반 goodput과 output token 기반 goodput을 섞지 않는다. 각각 분모와 성공 조건을 명시한다.

![가상의 부하에 따른 처리량과 goodput](assets/load-goodput.svg)

부하를 늘리면 throughput이 포화되고 queue latency가 증가할 수 있다. SLO를 초과하는 요청이 늘면 goodput은 감소할 수 있다. 그림은 이 현상을 설명하는 가상 함수이며 벤치마크가 아니다.

<br>

## Little's Law(리틀의 법칙)

안정적인 시스템에서 동일 관측 경계에 대해 평균 체류 요청 수 L, 평균 도착/완료율 λ, 평균 체류 시간 W 사이에 L=λW가 성립한다. 예: λ=5 req/s, W=20s이면 평균 100개 in-flight 요청이다. 이는 평균의 관계이며 p95나 순간 concurrency를 예측하지 않는다. queue가 지속적으로 증가하는 비정상 구간에서 정상상태 가정을 그대로 적용하지 않는다.

<br>

## GPU-hour와 token당 비용

GPU G개를 H시간 동안 할당하여 output token N개를 생성했다면 1M output token당 GPU-hour는 10^6 GH/N이다. 8 GPU를 1시간 사용하여 3.6M output token을 생성하면 약 2.22 GPU-hour/1M이다. input 계산, cache warmup, 실패, idle 및 P/D pool을 포함할지 명시한다. HBM 용량과 throughput의 차이 때문에 GPU 수를 늘리는 것만으로 비용이 줄지는 않는다.

예시: GPU당 시간 비용 c이면 GPU-only 비용은 cGH이고 전체 비용에는 CPU, 네트워크, storage, 전력·운영 비용 등이 포함될 수 있다. token 가격과 GPU 비용은 동일하지 않다.

<br>

## 벤치마크의 설계

| 독립 변수 | 통제·관측 |
|---|---|
| 요청률과 concurrency | open-loop arrival, closed-loop concurrency 분리 |
| input/output 길이 | 평균뿐 아니라 분포와 long-context bucket |
| prefix reuse | cold/warm, local/external cache |
| 모델/정밀도 | checkpoint, tokenizer, template, sampling, quality |
| 분산 배포 | TP/PP/DP/EP/PCP/DCP, topology, rank별 load |
| scheduler | MBT, MNS, admission, SD K, graph |
| 결과 | TTFT/ITL/TPOT/E2E, throughput, goodput, error, power |

warmup과 측정 구간을 분리하고 여러 번 반복하며 변동성을 기록한다. 동일 concurrency로만 비교하면 다른 latency 때문에 offered throughput이 바뀔 수 있다. 같은 arrival rate와 동일 SLO에서도 비교한다. 양자화 후에는 응답 품질을 검증하고, deterministic test와 stochastic 분포 검증을 구분한다.

공식: [vLLM online serving benchmark](https://docs.vllm.ai/en/latest/api/vllm/benchmarks/serve/). 원전: [DistServe](https://arxiv.org/abs/2401.09670), [Sarathi-Serve](https://arxiv.org/abs/2403.02310).
