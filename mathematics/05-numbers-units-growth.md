# 수의 표현, 비율, 단위와 성장률

[수학 목차](README.md) · [함수·로그](00-functions-exponents-logarithms.md) · [GPU](../hardware/README.md)

<br>

## 수량과 단위

1000이라는 수가 token인지, byte인지, FLOP인지 알지 못하면 연산 결과를 해석할 수 없다. 단위가 같은 수량은 더할 수 있지만 bytes와 seconds를 더할 수 없다. 나눗셈은 서로 다른 단위의 관계를 정의한다.

| 수량 | 단위 | 의미 |
|---|---|---|
| 연산량 F | FLOP | 부동소수점 연산 횟수 |
| 연산 속도 P | FLOP/s | 초당 연산 |
| 데이터량 B | byte | 옮기거나 보관할 데이터 |
| 대역폭 W | byte/s | 초당 전달량 |
| 산술 집약도 I | FLOP/byte | 이동 데이터당 연산 |

F/P와 B/W는 모두 second다. 실행과 전송이 완벽히 겹치면 전체 시간의 하한은 두 값 중 큰 값이다. 직렬 실행이라면 합이 기본 모델이다. 실제 장비는 launch, synchronization, memory latency와 utilization의 제약을 받는다.

십진 단위 GB=10^9 bytes와 이진 GiB=2^30 bytes를 구분한다. 80GB는 약 74.5GiB다. 모델 parameter 수는 element 개수이고 weight bytes는 dtype에 따라 달라진다. FP8이라도 scale, alignment, 다른 dtype의 tensor가 더해질 수 있다.

<br>

## 비율과 변화율

양의 기준값 a에서 b로 변하면 상대 변화율은 (b-a)/a. 100→150은 50% 증가, 반대로 150→100은 33.3% 감소다. 기준점이 다르다. 20% 향상 후 20% 하락은 1.2×0.8=0.96이다.

효율은 실제 / 이론 상한이다. throughput은 token/s, latency는 time/request다. throughput이 높아져도 개별 요청 latency가 증가할 수 있다.

<br>

## 성장률과 복잡도

![성장률 비교](assets/growth.svg)

가로축 n은 입력 크기, 세로축은 각 함수를 n=1 기준으로 정규화한 작업량이다. 선형 n은 입력 두 배에서 작업도 두 배, 이차 n²는 네 배, log₂(n)+1은 1만 증가한다. Big-O는 충분히 큰 n에서의 상한 성장 차수를 말하며 실제 kernel 실행시간 자체를 예측하지 않는다.

Dense attention score의 행렬 크기가 T×T인 이유는 query와 key의 모든 쌍을 비교하기 때문이다. KV cache의 logical state 크기는 token마다 일정 크기의 상태를 추가하는 구조에서 T에 비례한다. FlashAttention은 score 행렬 전체를 HBM에 저장하지 않고 tile로 연산하므로 공간 복잡도와 연산량은 구분한다.

<br>

## 계산 예제

1. 6 GiB를 50 GB/s로 이동할 때 하한: 6×2^30 / (50×10^9) ≈ 0.12885 s.
2. 1000 token/s 시스템에 20% throughput 개선을 적용하면 1200 token/s. 동일 workload의 총 실행시간 개선은 1-1/1.2≈16.7%.
3. 입력 길이가 4배면 full dense attention의 pair 수는 약 16배(정확한 causal pair 수의 비는 길이에 따라 조금 다름), token당 일정 크기의 KV 상태는 4배가 된다.

후속: [추론 엔진](../inference/engine-lifecycle.md), [분산 KV](../deployment/parallelism-and-kv.md).

<br>

## 비트와 바이트, 이론과 실측

1 byte=8 bits다. 400 Gb/s를 50 GB/s로 바꾸는 것은 단위 변환이며, 실제 payload가 50 GB/s로 흐른다는 보장은 아니다. 6 GiB는 6×2³⁰ bytes, 50 GB/s는 50×10⁹ bytes/s로 기준이 다르다. link encoding, packet overhead와 경합은 별도다. [물리 경로의 비용](../hardware/interconnect/08-path-budget.md).

Big-O는 점근적 상한이다. O(n²)이라고 반드시 정확히 n² 비율로 증가하는 것은 아니다. Θ(n²)는 일정 상수 범위 안의 양방향 성장 차수를 나타낸다.

<br>

<!-- lesson-nav:start -->
[이전: 확률과 정규화](04-probability-normalization.md) · [수학 목차](README.md) · [다음: 조건부 확률](06-probability-from-events.md)
<!-- lesson-nav:end -->
