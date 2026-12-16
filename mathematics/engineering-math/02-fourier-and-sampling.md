# 푸리에 분석, 표본화와 주파수

[수학 목차](../README.md)

<br>

## 신호의 시간 표현과 주파수 표현

신호 x(t)=sin(2πft)에서 f는 Hz(초당 반복 횟수), 주기는 1/f초다. 여러 서로 다른 주기의 파형을 더하면 복잡한 모양이 생긴다. 푸리에 분석은 그 합에서 각 주파수 성분의 크기와 위상을 구한다.

N개 균일 표본 x_n에 대해 Discrete Fourier Transform(이산 푸리에 변환, DFT)은

~~~math
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\qquad
x_n=\frac1N\sum_{k=0}^{N-1}X_k e^{2\pi i kn/N}
~~~

이다. 서로 다른 정수 주파수 기저의 내적이 0인 이유는 등비급수 Σr^n=(1-r^N)/(1-r)에서 r이 1이 아닌 N제곱근이면 분자가 0이기 때문이다. 같은 기저는 N으로 정규화된다. 이 성질로 각 성분을 분리·복원한다. FFT(Fast Fourier Transform, 고속 푸리에 변환)는 DFT 계산 알고리즘으로, 대표적인 radix-2 방법은 O(N log N)이다.

<br>

## 왜 샘플링 속도가 충분해야 하는가

표본화 주파수 f_s로 cos(2πft)를 측정하면 n번째 값은 cos(2πfn/f_s)다. f에 f_s를 더해도 표본에서 각도가 2πn만큼 달라져 값이 같다. 서로 다른 연속 신호가 같은 표본을 만드는 aliasing(에일리어싱)이다.

![같은 표본에 대응하는 서로 다른 파형](../assets/math-review-aliasing.svg)

그림은 f_s=8Hz에서 2Hz와 10Hz 코사인이다. 표본 시각 n/8에서 동일하다. 대역 제한 신호의 이상적 복원을 위해 표본화 정리에 따라 최고 주파수의 두 배보다 높은 sample rate 등을 만족해야 한다. 실제는 anti-alias filter와 유한 관측 구간, 잡음의 영향을 받는다.

<br>

## GPU와 물리 통신에의 적용

전기 channel의 주파수 응답은 어떤 주파수 성분이 감쇠하는지 설명한다. 데이터의 bit/s와 물리 주파수 대역 Hz는 서로 다른 단위지만 modulation과 channel 제약으로 연결된다. 이미지의 고주파는 급격한 공간적 변화, 저주파는 완만한 변화를 나타낼 수 있다. RoPE는 푸리에 변환 그 자체가 아니라 회전과 위상의 표현을 이용한다.

[전기 신호와 링크](../../hardware/interconnect/01-signals-and-links.md).

<br>

<!-- lesson-nav:start -->
[이전: 복소수와 회전](01-complex-and-rotation.md) · [상위 목차](README.md) · [다음: 미분방정식](03-differential-equations.md)
<!-- lesson-nav:end -->
