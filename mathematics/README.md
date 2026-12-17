# 수학 (Mathematics)

[홈](../README.md) · [AI 기초](../ai/README.md) · [개념 인덱스](../concepts/README.md)

수학식의 기호를 읽고, 정의에서 성질을 유도한 뒤 실제 AI와 하드웨어에 연결한다. 기초부터 시작한다면 아래 순서대로 읽는다. 모든 장의 하단에는 이전 문서, 상위 목차, 다음 문서가 있으며 마지막 장은 상위 목차에서 다른 분야로 이어진다.

<br>

## 학문별 분류

수학의 분야는 서로 겹치며 아래 구분은 학습용 분류다. 분야 전체를 끝내야 다음 분야로 넘어갈 수 있는 것은 아니다.

| 분야 | 내용 |
|---|---|
| [기초 산술과 수학 언어](00-math-primer/README.md) | 수, 분수, 기호, 수열, 그래프 |
| [정수론](number-theory/README.md) | 약수, 소수, 합동식, 정수 인덱스 |
| [이산수학](discrete-math/README.md) | 논리, 집합, 조합, 그래프 |
| [대수학과 함수](algebra/README.md) | 식, 방정식, 역함수, 지수·로그, 그래프 변환 |
| [기하학과 삼각함수](geometry/README.md) | 거리, 각도, 단위원, 삼각함수, 파형 |
| [선형대수학](linear-algebra/README.md) | 벡터, 행렬, 기저, 고유값, SVD |
| [해석학의 입문: 미적분](calculus/README.md) | 극한, 연속, 미분, 적분, 급수 |
| [확률론과 통계학](probability-statistics/README.md) | 사건, 분포, 추정, 우도, 정보이론 |
| [최적화](optimization/README.md) | 경사하강, 수렴, AdamW, Muon |
| [공학수학](engineering-math/README.md) | 복소수, 푸리에, 미분방정식, 수치해석 |
| [AI 응용: 활성화](activations/README.md) · [정규화](normalization/README.md) | 함수·미분·확률통계의 응용 |

<br>

## 기초부터 읽는 순서

~~~mermaid
flowchart TD
 A["산술과 수학 기호"] --> B["대수·함수·지수·로그"]
 A --> N["정수론·이산수학"]
 B --> G["기하·삼각함수"]
 B --> C["미적분"]
 B --> L["선형대수학"]
 N --> P["확률·통계"]
 C --> P
 G --> L
 C --> E["공학수학"]
 G --> E
 L --> E
 C --> O["최적화"]
 L --> O
 P --> O
 O --> I["AI 응용"]
 P --> I
 E --> I
~~~

처음에는 [기초 산술](00-math-primer/README.md) → [대수·함수](algebra/README.md) → [기하·삼각함수](geometry/README.md) → [선형대수](linear-algebra/README.md)와 [미적분](calculus/README.md) → [확률통계](probability-statistics/README.md)를 권한다. 정수론과 이산수학의 입문은 기초와 병행할 수 있다. 공학수학과 최적화는 앞에서 읽은 개념을 결합한다. 필요한 수식이 등장할 때 관련 학문으로 돌아가는 것도 정상적인 학습 방식이다.

<br>

## 서로 다른 과목을 함께 읽어야 하는 지점

| 궁금한 문제 | 먼저 읽을 근거 | 그 근거가 쓰이는 계산 |
|---|---|---|
| 직교하는 고유방향이 왜 존재할까 | [닫힌 구간의 극값과 단위구면](calculus/00-limits-and-continuity.md) | [스펙트럼 정리](linear-algebra/03-eigen.md) → [저랭크 근사의 두 오차](linear-algebra/05-svd-and-pca.md) |
| 표본에서 평균을 빼면 왜 한 차원이 줄까 | [직교기저와 투영](linear-algebra/04-basis-and-inverse.md) | [표본분산과 t분포](probability-statistics/02-statistical-inference.md) → [층 정규화의 미분](normalization/01-statistics-and-gradients.md) |
| 보폭을 줄이면 항상 더 정확해질까 | [테일러 오차](calculus/07-series-and-integration.md) | [이산화 오차](engineering-math/03-differential-equations.md)와 [잡음이 있는 경사하강](optimization/01-gradient-and-adam.md) |

<br>

## 논문 수식에서 대수학으로 돌아가기

[대수학(algebra) 개념서](algebra/README.md)에서 기호를 읽는 순서와 각 식의 유도 위치를 찾을 수 있다. 분모를 지워도 되는지 궁금하면 [약분과 정의역](algebra/02a-domain-and-sign.md), 평균을 왜 빼는지 궁금하면 [완전제곱과 제곱 오차](algebra/02-polynomials-and-equations.md), 토큰마다 로그를 더하는 이유가 궁금하면 [확률의 곱과 로그](algebra/09-logarithms-in-ai.md)에서 시작한다.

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

기술 문서에서 수학으로 돌아올 때는 읽던 식에서 출발한다.

| 기술에서 만난 문제 | 먼저 읽을 계산 | 이어서 읽을 이론 |
|---|---|---|
| 언어 모델의 다음 토큰 손실 | [조건부 확률의 곱](06-probability-from-events.md) | [로그 확률과 손실의 미분](07-softmax-cross-entropy.md) |
| 이미지와 문장 벡터의 유사도 | [내적과 투영](linear-algebra/06-vector-operations.md) | [역코사인과 각도 복원](geometry/04-inverse-trigonometry.md) |
| GPU의 행렬곱 연산량과 오차 | [행과 열의 합산](linear-algebra/02-matrix-as-map.md) | [표현 간격과 조건수](engineering-math/04-numerical-precision.md) |
| 분산 추론의 통신 하한과 전체 p95 | [수량과 단위](05-numbers-units-growth.md) | [요청별 짝과 분위수](probability-statistics/02-statistical-inference.md) |
| 회전 위치 임베딩과 신호 처리 | [각도와 주기](geometry/03-amplitude-frequency-phase.md) | [복소 회전](engineering-math/01-complex-and-rotation.md)과 [표본화](engineering-math/02-fourier-and-sampling.md) |
| 추측적 디코딩의 기대 수락 길이 | [분포가 겹치는 질량](probability-statistics/03-information-theory.md) | [등비합과 위치별 조건](00-math-primer/09-sequences-and-series.md) |

[행렬곱·GEMM·QKV](../llm/attention/00a-matrix-gemm-to-qkv-from-zero.md) · [Attention](../llm/attention/00-foundations.md) · [VLM](../vlm/README.md) · [추측적 디코딩](../inference/speculative-decoding/03-exact-sampling.md) · [하드웨어 통신](../hardware/interconnect/README.md) · [배포 최적화](../deployment/fundamentals/README.md).

그래프는 부호, 계수, 정의역, 축, 이동을 한 번에 하나씩 바꿔 기준 함수와 비교한다. [다항식·방정식·역함수 그림](plot_algebra.py)은 <code>python mathematics/plot_algebra.py</code>로 재생성한다. [그래프 생성 코드](plot_atlas.mjs)는 비교 그림의 원본이다. [추가 비교 그래프](plot_atlas_extra.mjs)는 도함수·분포·행렬변환을 그린다. 그래프는 정의된 함수의 수치 평가를 나타내며 실제 모델의 활성화 분포나 벤치마크가 아니다. 축과 단위를 확인한다. [단위원과 파형, 코사인·탄젠트, 테일러 오차, 분포와 정보량, 주파수 성분](plot_lessons.py)는 저장소 루트에서 NumPy와 Matplotlib을 설치한 뒤 <code>python mathematics/plot_lessons.py</code>로 생성한다. [기초 함수·활성화·할선·리만 합 그림](plot_examples.py)은 <code>python -B mathematics/plot_examples.py</code>로 만든다. [기존 그래프 생성 코드](plot_math.py)와 [보강 그래프 생성 코드](plot_review_figures.py), [기초 교재 그래프 생성 코드](plot_foundation_figures.py)를 제공한다. [이산화 간격 비교](plot_euler.py)와 [고유방향과 학습률 그림](plot_spectral.py)은 파이썬 표준 라이브러리만으로 생성한다. 기존 생성기 중 파일명이 plot_math.py, plot_review_figures.py, plot_foundation_figures.py인 세 개는 비교용 그림을 assets/reproduced에 저장하므로 원본과 배치가 다를 수 있다. [학습 지도](../learning-paths/core-forge.md).

참고 교재: [OpenStax](https://openstax.org/subjects/math), [Mathematics for Machine Learning](https://mml-book.github.io/), [NIST Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/). 수식·설명의 적용 조건을 구분한다.

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 수학을 읽는 법](00-math-primer/README.md)
<!-- lesson-nav:end -->
