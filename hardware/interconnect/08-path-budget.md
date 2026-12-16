# 경로별 대역폭과 지연의 계산

[목차](README.md) · [물리 병목](04-topology-and-bottlenecks.md) · [분산 배포](../../deployment/fundamentals/04-parallelism.md)

<br>

## 400G HCA인데 31.5 GB/s보다 높게 갈 수 없는 경우

400 Gb/s를 8로 나누면 50 GB/s다. PCIe Gen4 x16의 128b/130b encoding 이후 상한은 16 GT/s×16 lanes×128/130÷8≈31.51 GB/s다. Gen5 x16은 63.02 GB/s, Gen5 x8은 31.51 GB/s다. 가상의 HCA가 host/GPU에서 payload를 모두 해당 PCIe link로 가져온다면 한 방향 최대 지속률은 min(50,31.51)=31.51 GB/s 이하이다.

이것은 line encoding 이후의 PCIe upper bound를 사용한 계산으로 TLP overhead, credit, DMA engine, HCA protocol overhead, GPU memory, queue를 제외한다. 31.51 GB/s가 실측 보장값은 아니다. IB 세대의 advertised rate와 PCIe raw rate는 각자의 encoding/FEC 정의가 있으므로 overhead를 임의로 중복 차감하지 않는다.

<br>

## 4KiB와 4GiB가 다른 성능을 보이는 이유

단순 전송 시간 T(S)=L+S/B에서 L은 고정 지연, B는 유효 대역폭, S는 bytes다. 측정 처리율은 S/T(S)다. S가 작을수록 L의 비중이 커진다. L=2μs, B=50 GB/s라면 4KiB 전송은 약 2.082μs, 처리율 약 1.97 GB/s다. 1MiB이면 약 22.97μs, 처리율 약 45.65 GB/s다.

![message size와 유효 처리율](assets/message-size.svg)

이 식은 단일 직렬화 비용과 하나의 고정 지연을 가정한다. QP concurrency 및 pipeline이 latency를 숨기면 실제 benchmark의 형태가 달라진다.

<br>

## Bandwidth-Delay Product와 outstanding request

Bandwidth-Delay Product(대역폭-지연 곱, BDP)는 전송률 B를 유지하려면 왕복 지연 R 동안 경로에 유지해야 할 데이터의 대략적 양 B×R이다.

~~~math
W_{\rm flight}\ge B R
~~~

가령 PCIe memory read의 왕복 지연을 500ns, 목표 throughput을 50 GB/s로 가정하면 동시에 약 25,000 bytes가 outstanding이어야 한다. 한 요청당 512 bytes라면 최소 49개 정도의 outstanding read가 필요하다. 16개만 유지할 수 있다면 단순 window/RTT 상한은 16×512/500ns≈16.384 GB/s다.

~~~math
B_{\rm window}\le\frac{N_{\rm outstanding}S_{\rm req}}{R}
~~~

![outstanding read 수와 전송률](assets/outstanding-read.svg)

이 숫자는 특정 PCIe controller의 측정값이 아니다. tag 수, credit, completion fragmentation, MPS/MRRS, DMA engine, 다른 flow, 실제 latency가 달라진다. RDMA의 QP depth 또는 network credit window도 비슷한 사고로 이해할 수 있으나 서로 같은 protocol resource가 아니다.

<br>

## 스위치 uplink와 집계 대역폭

가상 dual-port HCA에 400G port 두 개가 있고 host PCIe Gen5 x16 하나를 공유한다고 하자. 네트워크 port 합은 한 방향 100 GB/s지만 해당 PCIe를 거치는 payload 합은 63.02 GB/s 이하이다. GPU가 서로 다른 두 HCA와 독립적인 PCIe link를 사용할 때도 상위 root complex, CPU fabric 또는 switch uplink를 공유하면 그 구간이 제한될 수 있다.

가상 leaf switch가 16개 400G host-facing ports, 8개 400G uplinks를 가진 경우 cross-leaf cut의 한 방향 용량은 400 GB/s다. host-facing 요구량은 800 GB/s이므로 2:1 oversubscription이다. 모든 flow가 균등하고 외부로 향한다는 가정에서 평균 25 GB/s/host 이하이다. 실제 routing과 traffic matrix에 따라 일부 flow의 속도는 달라진다.

<br>

## PDD와 MoE의 물리 비용 연결

PDD(Prefill-Decode Disaggregation, 프리필·디코드 분리)에서 logical KV 6 GiB를 보내는 요청의 payload가 한 link에 모두 흐른다고 가정한다. 유효 전송률 50 GB/s에서는 128.85ms, 25 GB/s에서는 257.70ms가 이상적 serialization 시간이다. HBM의 TB/s 사양을 사용하면 이 network 비용을 과소평가한다. KV sharding, prefix reuse, transfer overlap, staging 및 실제 measured bandwidth를 계산에 반영한다.

EP(Expert Parallelism, 전문가 병렬화)에서는 한 iteration의 token dispatch와 combine이 rank 사이 link에 걸린다. 가령 remote token-expert pair 8192개, hidden size 4096, BF16(2 bytes)이면 한 방향 logical activation은 64 MiB, dispatch+combine은 128 MiB다. 동일 bottleneck을 두 단계에서 순차 사용하고 유효 25 GB/s라면 약 5.37ms의 payload 시간 하한이다. 실제 구현은 압축·local route·overlap·padding을 포함하고 각 방향 및 rank의 traffic이 다르다.

<br>

## 설계는 링크별로 기록한다

| segment | 방향 | capacity | 공유 대상 | 검증 |
|---|---|---|---|---|
| GPU memory → PCIe | GPU read completion | actual Gen × width | GPU P2P / HCA | topology, link state, benchmark |
| HCA port | outbound | negotiated rate | QP / GPU flows | port counter delta |
| leaf uplink | outbound | active links | other hosts / rails | switch port counters |
| remote PCIe | HCA write | actual Gen × width | remote devices | GPU RDMA, AER |

capacity와 measured throughput이 다른 이유는 한 개가 아니다. 가능한 경로의 최소 cut, outstanding window, fixed latency, error recovery, flow control, queueing 및 synchronization을 동시에 고려한다. 병목을 찾았다는 것은 이론 상한과 실측 차이를 설명할 수 있는 증거가 확보되었다는 뜻이다.

공식 근거: [PCIe 6.0](https://pcisig.com/pci-express-6.0-specification), [Quantum-2 hardware](https://networking-docs.nvidia.com/qm97x0hw/introduction), [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/). 수치는 독립적인 설명용 계산이며 제품 benchmark가 아니다.
