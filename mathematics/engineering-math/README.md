# 공학수학 (Engineering Mathematics)

[수학 목차](../README.md) · [미적분](../calculus/README.md) · [하드웨어](../../hardware/README.md)

<br>

## 읽는 순서

1. [복소수와 회전](01-complex-and-rotation.md)
2. [푸리에 분석과 표본화](02-fourier-and-sampling.md)
3. [미분방정식](03-differential-equations.md)
4. [수치해석과 정밀도](04-numerical-precision.md)

<br>

## 복소수, 회전과 푸리에

복소 지수의 정의에는 [급수와 오차](../calculus/07-series-and-integration.md), 표본의 복원에는 [등비합](../00-math-primer/09-sequences-and-series.md)이 쓰인다. 3장에서는 입력을 일정하게 유지할 때 상태가 바뀌는 식을 구하고 라플라스 변환으로 초기조건을 다룬다.

실수에서 x²=-1의 해는 없다. i²=-1로 정의하여 a+bi 형태의 수 체계를 확장하면 평면에서 크기와 회전을 표현할 수 있다. Euler formula(오일러 공식) e^(iθ)=cosθ+i sinθ는 복소 지수와 삼각함수를 연결한다. 곱셈은 위상 각도를 더하고 크기를 곱한다.

Fourier Transform(푸리에 변환)은 신호를 주파수 성분으로 분해한다. 주기 함수의 내적과 직교성이 서로 다른 주파수 성분을 구분하는 근거다. 유한한 N개 표본의 Discrete Fourier Transform(이산 푸리에 변환, DFT)은

~~~math
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N}
~~~

이다. 각 k의 복소 기저와 신호의 대응 정도를 계산한다. Fast Fourier Transform(고속 푸리에 변환, FFT)은 DFT를 더 효율적으로 계산하는 알고리즘 계열이다. RoPE(Rotary Position Embedding, 회전 위치 임베딩)는 벡터의 2차원 성분 쌍을 위치별 각도로 회전한다. Fourier transform 그 자체와는 다른 연산이지만 회전과 위상 표현이 연결된다.

<br>

## 미분방정식과 상태

미분방정식은 상태의 변화율로 상태의 움직임을 표현한다. dx/dt=-ax, a>0이면 x(t)=x(0)e^(-at)다. 변화율이 현재 크기에 비례하여 줄어드는 계다. State Space Model(상태공간 모델, SSM)의 선형 연속 형태는 dx/dt=Ax+Bu, y=Cx+Du다. 이산화하여 recurrence로 구현할 수 있으며 이산화 방식과 안정성 조건을 구분한다.

<br>

## 수치해석과 부동소수점

정확한 수학식도 유한 정밀도에서는 오차가 발생한다. 큰 수끼리 뺄 때 유효 자릿수가 사라지는 cancellation, 표현 범위를 넘는 overflow, 작은 값이 0에 가까워지는 underflow가 대표적이다. Log-sum-exp의 최대값 이동은 overflow를 피하기 위한 동치 변형이다.

Condition number(조건수)는 입력의 작은 상대 오차가 출력에서 얼마나 증폭될 수 있는지 나타낸다. 가역 행렬 A의 2-norm 조건수는 σ_max/σ_min이다. 작은 singular value는 역변환에서 오차를 크게 확대할 수 있다. 이는 계산 알고리즘 자체의 안정성과 구분한다.

[선형대수와 rank](../08-linear-maps-and-rank.md) · [수치 정밀도와 GPU](../../hardware/gpu/05-numerical-precision-and-tensor-cores.md) · [recurrent attention](../../llm/attention/03-linear-recurrent-attention.md).

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 복소수와 회전](01-complex-and-rotation.md)
<!-- lesson-nav:end -->
