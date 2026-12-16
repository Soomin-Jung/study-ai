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

이다. 상태가 $n$개, 입력이 $m$개, 출력이 $p$개인 열벡터 관례에서 $A,B,C,D$는 차례로 $n\times n,n\times m,p\times n,p\times m$이다. 시간 원점을 현재 단계로 옮기고 $A,B$를 고정한다. 행렬 지수는 $I+At+(At)^2/2!+\cdots$이며 각 항이 $A$와 교환한다. 항별 미분하면 $\frac{d}{dt}e^{-At}=-Ae^{-At}$다. 따라서

~~~math
\frac{d}{dt}(e^{-At}x(t))
=-Ae^{-At}x(t)+e^{-At}(Ax(t)+Bu_n)=e^{-At}Bu_n .
~~~

0에서 $h$까지 적분하고 왼쪽에 $e^{Ah}$를 곱하면 초기 상태 항과 $\int_0^h e^{A(h-t)}B u_n\,dt$가 남는다. $\tau=h-t$로 바꾸면 적분의 양 끝이 뒤집히고 미분의 음수와 상쇄되어 위 식이 된다. $A=0$이면 지수는 $I$이므로 $x_{n+1}=x_n+hBu_n$이다.

A가 가역일 때 적분 항을 A⁻¹(e^(Ah)-I)B로 쓸 수 있다. 가역이 아니면 원래 적분 식이 유효하다. 실제 Mamba 등은 입력에 의존하는 선택적 상태 업데이트 등 추가 구조를 포함하므로 이 선형 시불변 예와 동일하지 않다.

[순환 어텐션](../../llm/attention/03-linear-recurrent-attention.md) · [고유값](../linear-algebra/03-eigen.md).

<br>

## 시간의 미분을 대수식으로 바꾸는 라플라스 변환

외부 입력 $u(t)$가 있는 $x'+ax=u$에서는 입력마다 다른 누적항이 생긴다. 시간에 따라 감소하는 가중치를 곱해 적분하면 미분항을 곱셈으로 바꿀 수 있다. 실수 $s$가 충분히 커서 적분이 수렴하고 $e^{-st}x(t)$가 무한대에서 0으로 간다고 하자. $x$는 연속이고 구간별로 연속 미분 가능하다고 둔다.

~~~math
X(s)=\int_0^\infty e^{-st}x(t)\,dt,\qquad
\int_0^\infty e^{-st}x'(t)\,dt=-x(0)+sX(s).
~~~

두 번째 등식은 부분적분에서 위 경계가 0, 아래 경계가 초기값이 되는 결과다. 같은 방식으로 입력을 변환한 값을 $U(s)$라 하면 $(s+a)X(s)=x(0)+U(s)$다. 입력이 0이면 $X(s)=x(0)/(s+a)$이다. 실제로 $x(0)e^{-at}$를 정의에 넣으면 $s+a>0$에서 같은 값이 나온다. 이것이 단측 Laplace transform(라플라스 변환)으로 초기조건을 식에 포함하는 방법이다. 일반 이론에서는 $s$를 복소수까지 확장한다.

<br>

<!-- lesson-nav:start -->
[이전: 푸리에 분석과 표본화](02-fourier-and-sampling.md) · [상위 목차](README.md) · [다음: 수치해석과 정밀도](04-numerical-precision.md)
<!-- lesson-nav:end -->
