# 미분방정식과 상태의 변화

[수학 목차](../README.md)

<br>

## 현재 상태가 변화율을 결정한다

dx/dt=-ax(a>0)는 값 x가 클수록 더 빨리 줄어든다는 식이다. x≠0인 구간에서 변수 분리 dx/x=-a dt 후 적분하면 ln|x|=-at+C이다. 초기값 x(0)=x₀에서 x=x₀e^(-at)를 얻고, x₀=0이면 항상 0도 해다. a의 단위는 1/s, 1/a는 시간상수다.

![지수 감소와 시간상수](../assets/math-review-decay.svg)

<br>

## 연속식을 컴퓨터에서 계산한다

시간 간격 h에서 x(t+h)≈x(t)+h x'(t)라는 일차 근사를 쓰면 Forward Euler(전진 오일러) 방법 x_(n+1)=(1-ah)x_n이다. 정확한 한 step은 e^(-ah)x_n이다. a,h>0에서 Euler는 |1-ah|<1, 즉 ah<2일 때 점차 0으로 감소한다(부호 진동 가능). 정확한 해는 모든 h>0에서 감소하는 크기를 갖는다. 수학 모델의 안정성과 수치 이산화의 안정성은 다르다.

<br>

## 상태공간 모델

State Space Model(상태공간 모델, SSM)의 선형 연속형은 x'=Ax+Bu, y=Cx+Du다. x는 내부 상태, u는 입력, y는 출력이다. 일정한 시간 간격 h에서 입력을 고정하는 zero-order hold를 가정하면

~~~math
x_{n+1}=e^{Ah}x_n+\left(\int_0^h e^{A\tau}B\,d\tau\right)u_n
~~~

이다. 행렬 지수 e^(Ah)는 멱급수로 정의된다. A가 가역일 때 적분 항을 A⁻¹(e^(Ah)-I)B로 쓸 수 있다. 가역이 아니면 원래 적분 식이 유효하다. 실제 Mamba 등은 입력에 의존하는 선택적 상태 업데이트 등 추가 구조를 포함하므로 이 선형 시불변 예와 동일하지 않다.

[순환 어텐션](../../llm/attention/03-linear-recurrent-attention.md) · [고유값](../linear-algebra/03-eigen.md).

<br>

<!-- lesson-nav:start -->
[이전: 푸리에 분석과 표본화](02-fourier-and-sampling.md) · [상위 목차](README.md) · [다음: 수치해석과 정밀도](04-numerical-precision.md)
<!-- lesson-nav:end -->
