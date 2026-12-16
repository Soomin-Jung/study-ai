# 수학 (Mathematics)

[홈](../README.md) · [AI 기초](../ai/README.md) · [개념 인덱스](../concepts/README.md)

수학식의 기호를 읽고, 정의에서 성질을 유도한 뒤 실제 AI와 하드웨어에 연결한다. 기초부터 시작한다면 아래 순서대로 읽는다. 모든 장의 하단에는 이전 문서, 상위 목차, 다음 문서가 있으며 마지막 장은 상위 목차에서 다른 분야로 이어진다.

<br>

## 기초부터 읽기

| 순서 | 분야 | 읽는 내용 |
|---|---|---|
| 1 | [수학을 읽는 법](00-math-primer/README.md) | 수, 자릿값, 분수, 기호, 그리스 문자, 그래프, 등식, 수열, 삼각함수 |
| 2 | [대수, 함수, 지수와 로그](algebra/README.md) | 문자 계산, 방정식, 역함수, 지수법칙, 로그 법칙, 밑 2·10·e |
| 3 | [선형대수](linear-algebra/README.md) | 벡터와 내적, 행렬곱, 소거법, 기저, 역행렬, 고유값, SVD, PCA |
| 4 | [미적분](calculus/README.md) | 극한, 미분법, 적분법, 자연상수 e, 급수와 Taylor 근사 |
| 5 | [확률과 통계](probability-statistics/README.md) | 경우의 수, 확률변수, 평균·분산, 우도, 표본화, 신뢰구간, 정보이론 |
| 6 | [활성화 함수](activations/README.md) | 개별 함수의 출력, 미분, 포화, GLU |
| 7 | [정규화](normalization/README.md) | LayerNorm, RMSNorm, 통계량과 Jacobian |
| 8 | [최적화](optimization/README.md) | 경사하강, 수렴, AdamW, Muon |
| 9 | [공학수학](engineering-math/README.md) | 복소수, 회전, 푸리에, 표본화, 미분방정식, 정밀도 |

<br>

## 응용 교재

아래 기존 장들은 수학을 실제 구현에 연결한다. 기초 장을 먼저 읽고 필요에 따라 참조한다. 이 목록 자체에도 순차적인 이동 링크가 있다.

1. [함수와 로그](00-functions-exponents-logarithms.md)
2. [미분과 최적화](01-functions-calculus.md)
3. [활성화 함수와 FFN](02-activations.md)
4. [벡터·행렬·공간](03-linear-algebra.md)
5. [확률과 정규화](04-probability-normalization.md)
6. [수량, 단위와 성장률](05-numbers-units-growth.md)
7. [조건부 확률](06-probability-from-events.md)
8. [Softmax와 교차 엔트로피](07-softmax-cross-entropy.md)
9. [선형변환, rank와 LoRA](08-linear-maps-and-rank.md)

<br>

## 기술과 연결하기

[행렬곱·GEMM·QKV](../llm/attention/00a-matrix-gemm-to-qkv-from-zero.md) · [Attention](../llm/attention/00-foundations.md) · [VLM](../vlm/README.md) · [추측적 디코딩](../inference/speculative-decoding/03-exact-sampling.md) · [하드웨어 통신](../hardware/interconnect/README.md) · [배포 최적화](../deployment/fundamentals/README.md).

그래프는 정의된 함수의 수치 평가를 나타내며 실제 모델의 활성화 분포나 벤치마크가 아니다. 축과 단위를 확인한다. [기존 그래프 생성 코드](plot_math.py)와 [보강 그래프 생성 코드](plot_review_figures.py), [기초 교재 그래프 생성 코드](plot_foundation_figures.py)를 제공한다. [학습 지도](../learning-paths/core-forge.md).

참고 교재: [OpenStax](https://openstax.org/subjects/math), [Mathematics for Machine Learning](https://mml-book.github.io/), [NIST Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/). 수식·설명의 적용 조건을 구분한다.

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 수학을 읽는 법](00-math-primer/README.md)
<!-- lesson-nav:end -->
