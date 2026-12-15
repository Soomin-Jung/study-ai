# Mathematics — 수학적 원리

[홈](../README.md) · [AI](../ai/README.md) · [개념 인덱스](../concepts/README.md)

공식을 사용하는 법보다 함수가 어떤 정보를 변화시키는지 먼저 이해한다.

<br>

## 처음부터 시작하는 길

- [수학 읽기: 숫자, 기호, 그리스 문자, 그래프, 증명](00-math-primer/README.md)
- [미적분: 변화율, 연쇄법칙, 적분](calculus/README.md)
- [최적화](optimization/README.md)
- [공학수학](engineering-math/README.md)
- [확률과 통계](probability-statistics/README.md)
- [활성화 함수 개별 사전](activations/README.md)
- [정규화](normalization/README.md)

<br>

| 장 | 내용 | 연결 |
|---|---|---|
| 00 | [함수·지수·로그](00-functions-exponents-logarithms.md) | logit, likelihood, loss |
| 01 | [미분·최적화](01-functions-calculus.md) | 역전파, gradient |
| 02 | [활성화 함수](02-activations.md) | ReLU, GELU, SiLU, SwiGLU |
| 03 | [벡터·행렬·공간](03-linear-algebra.md) | QKV, cosine, LoRA |
| 04 | [확률·정보이론·정규화](04-probability-normalization.md) | softmax, CE, KL, RMSNorm |

[기존 그래프 생성 코드](plot_math.py) · [Core Forge 학습 지도](../learning-paths/core-forge.md). 추가 주제는 선형대수 기초부터 SVD, 확률 분포와 조건부 확률, 수치해석, 최적화, Fourier, 정보이론으로 확장한다. 기존 이관 문서는 원전 재검증 전이다.

## 기초 심화 교재

- [수의 표현, 비율, 단위와 복잡도](05-numbers-units-growth.md) — FLOPs, bytes, 대역폭, 성장률
- [확률의 구조와 조건부 확률](06-probability-from-events.md) — Bayes, chain rule, likelihood
- [Softmax와 cross entropy의 유도](07-softmax-cross-entropy.md) — 정규화, gradient, 안정성
- [선형대수의 정보 변환과 행렬 분해](08-linear-maps-and-rank.md) — rank, projection, SVD, LoRA

- [선형대수 입문](linear-algebra/README.md) — 스칼라, 벡터, 행렬곱, 고유값과 공간 변환

<br>

## 다른 교재와 시각 자료

수학의 직관과 그래프를 먼저 이해한 뒤 [행렬곱·GEMM·QKV](../llm/attention/00a-matrix-gemm-to-qkv-from-zero.md), [Attention 기초](../llm/attention/00-foundations.md), [VLM](../vlm/README.md)로 이어진다. 이 영역에서는 공통 원리를 설명하고, 해당 기술의 구현은 각 정본에 연결한다.

그래프는 명시된 정의역에서 이론 함수를 수치로 평가한 그림이며 실제 모델의 활성화 분포가 아니다. 축과 단위를 확인하고, 초기 교재의 그래프는 [Python 생성 코드](plot_math.py)로 재생성할 수 있다. 추가로 샘플링과 푸리에 분석, Muon을 포함한 최적화 방법, 수치 정밀도, 정보 압축은 심화 확장 주제다.
