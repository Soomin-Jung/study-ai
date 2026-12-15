# FlashAttention (2022)

Dao et al. · [arXiv v2](https://arxiv.org/abs/2205.14135v2)

검토 범위: 공개 초록 및 핵심 아이디어의 독립 해설. 논문 전체의 실험 재현은 아님.

<br>

## 문제와 해법

Attention의 중간 score 행렬을 HBM에 기록하고 다시 읽으면 길이가 증가함에 따라 데이터 이동이 커진다. FlashAttention은 타일링으로 GPU 내부 SRAM에서 데이터를 재사용하는 IO-aware 정확 attention 알고리즘을 제안했다.

부분 score 집합의 최대값 m_A,m_B와 지수합 l_A,l_B를 저장한다. 전체 max m=max(m_A,m_B)라면

~~~math
l=e^{m_A-m}l_A+e^{m_B-m}l_B
~~~

이다. 서로 다른 기준점으로 계산한 부분 지수합을 공통 max로 맞춘 것이다. Value 가중합도 같은 계수로 결합할 수 있다. 전체 score를 한꺼번에 저장하지 않아도 된다.

Dense attention의 기본 pair 비교량이 없어지는 것은 아니다. tile, dtype, GPU, mask 및 workload에 따라 실제 성능이 달라진다. [CUDA 커널](../hardware/cuda/08-llm-kernels.md).
