# 표본, 추정, 신뢰구간과 지표 해석

[수학 목차](../README.md)

<br>

## 모집단과 표본

전체 관심 대상의 분포를 모집단, 일부 관측을 표본이라 한다. N개 관측 x_i의 평균 x̄=Σx_i/N이다. 독립 동일분포(IID, Independent and Identically Distributed)를 가정하면 E[x̄]=μ이고 Var(x̄)=σ²/N이다. 분산의 합에서 공분산이 0이므로 N으로 나눠지는 것이다. 독립이 아니면 공분산 항이 추가된다.

표본 평균으로 중심을 정하면 Σ(x_i-x̄)=0이므로 N개의 편차는 독립적인 자유도를 N-1개만 갖는다. 실제로 E[Σ(X_i-x̄)²]=(N-1)σ²이므로 s²=Σ(x_i-x̄)²/(N-1)은 IID에서 모집단 분산의 불편 추정량이다. N은 2 이상이어야 한다. 정규화 층이 사용하는 population-style variance와 목적이 다르다.

<br>

## 표준오차와 신뢰구간

표준오차(Standard Error)는 추정량의 표준편차다. 평균의 표준오차는 IID에서 σ/√N이고 σ를 모르면 s/√N로 추정한다. 모집단 정규성과 IID를 가정하면 평균의 95% 신뢰구간은 x̄±t_(0.975,N-1) s/√N이다. 큰 표본에서는 약 1.96을 사용할 수 있는 조건이 있다. 예: x̄=100ms, s=20ms, N=100이면 근사 구간 [96.08,103.92]ms다.

95%는 반복하여 같은 절차를 수행할 때 만들어진 구간 중 참 평균을 포함하는 비율에 관한 진술이다. 특정 고정 구간의 참 평균이 95% 확률로 존재한다는 베이지안 진술과 다르다. 서비스 요청이 시간적으로 상관되어 있으면 이 단순 구간이 지나치게 좁아질 수 있다.

<br>

## Percentile은 왜 더하거나 평균 내면 안 되는가

분포의 p 분위수는 inf{x:F(x)≥p}로 정의할 수 있다. 표본에서는 순위 및 보간 규칙이 다양하다. 요청 100개 중 95개가 10ms, 5개가 1000ms라면 nearest-rank 방식의 p95는 10ms, 평균은 59.5ms다. 같은 평균에서도 꼬리가 전혀 다를 수 있다.

두 phase가 각각 드물게 느려지고 느린 요청이 서로 다르면 합의 꼬리가 바뀐다. 따라서 p95(A+B)는 일반적으로 p95(A)+p95(B)와 다르다. replica별 p95의 평균도 전체 요청 p95가 아니다. 원시 표본 또는 호환 histogram bucket을 합친 뒤 계산한다.

<br>

## 비교 실험

동일 workload, warmup, 측정 구간, arrival rate를 유지한다. 여러 독립 실행 단위로 통계량과 변동성을 계산한다. 연속 요청을 무조건 IID로 취급하지 않는다. A/B 성능 차이와 실용적 크기, 측정 불확실성을 구분한다.

참고: [NIST Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/). [메트릭](../../deployment/fundamentals/09-metrics.md).

<br>

<!-- lesson-nav:start -->
[이전: 평균·분산·공분산](04-expectation-and-covariance.md) · [상위 목차](README.md) · [다음: 우도, 표본화와 추정](05-likelihood-and-sampling.md)
<!-- lesson-nav:end -->
