# LLM kernel: reduction, fusion과 online softmax

[목차](README.md) · [Softmax 유도](../../mathematics/07-softmax-cross-entropy.md) · [정규화](../../mathematics/normalization/README.md)

<br>

## Reduction(축소 연산)

평균, 최대값, 합은 여러 값을 하나로 줄인다. 예를 들어 8개 값을 합할 때 한 스레드가 순서대로 7번 더할 수도 있고, 독립된 4쌍을 먼저 더하고 2쌍, 1쌍을 더하는 트리 형태로 계산할 수도 있다. 전체 덧셈 수는 동일하지만 충분한 병렬 자원에서 의존 깊이를 줄인다.

~~~mermaid
flowchart TD
 A["a+b"] --> E["(a+b)+(c+d)"]
 B["c+d"] --> E
 C["e+f"] --> F["(e+f)+(g+h)"]
 D["g+h"] --> F
 E --> G["Total"]
 F --> G
~~~

부동소수점 덧셈은 결합법칙이 정확히 유지되지 않으므로 reduction 순서에 따라 마지막 비트가 달라질 수 있다.

<br>

## Fusion(연산 융합)

RMSNorm은 제곱, 합, 평균, 역제곱근, scale 적용을 포함한다. 각 연산을 별도 kernel로 실행하면 중간 tensor를 반복해 global memory에 기록하고 다시 읽을 수 있다. fusion은 가능한 연산을 하나의 kernel에서 처리해 중간 이동과 launch를 줄인다. 모든 연산을 합치는 것이 항상 유리한 것은 아니다. register pressure, synchronization, 병렬성 제약을 고려한다.

<br>

## Attention과 IO 비용

일반 attention은 QKᵀ score, softmax, value 곱을 계산한다. T×T score를 HBM에 모두 저장하면 context가 길어질수록 중간 메모리와 이동량이 커진다. FlashAttention은 tile마다 score를 계산하고 online softmax의 최대값과 합을 갱신하여 전체 score를 HBM에 저장할 필요를 줄인다.

~~~math
m=\max(m_1,m_2),\quad
l=e^{m_1-m}l_1+e^{m_2-m}l_2
~~~

m은 두 구간의 전역 최대값, l은 공통 최대값으로 정렬한 지수합이다. value의 가중합도 같은 scale로 합친 뒤 l로 나누면 정확한 softmax attention을 계산할 수 있다(실수 연산 기준). FlashAttention은 dense attention의 본질적인 pair 비교를 무조건 제거하는 알고리즘이 아니다.

원전: [FlashAttention (2022)](https://arxiv.org/abs/2205.14135). [DCP와 partial softmax](../../deployment/parallelism-and-kv.md).
