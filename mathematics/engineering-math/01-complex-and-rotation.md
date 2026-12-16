# 복소수와 회전

[수학 목차](../README.md) · [삼각함수](../00-math-primer/06-trigonometry.md)

<br>

## 복소수는 두 실수의 구조다

i²=-1인 i를 도입한다. z=a+bi를 복소평면의 (a,b)로 나타내면 크기 |z|=√(a²+b²)이고 켤레(conjugate)는 a-bi다. z z*=a²+b²이다. z≠0일 때 1/z=z*/|z|²로 나눗셈을 정의할 수 있다.

두 수의 곱 (a+bi)(c+di)=(ac-bd)+(ad+bc)i다. i를 곱하면 (a,b)→(-b,a), 즉 90° 회전이다.

<br>

## 실수의 지수급수에서 회전으로

[테일러 나머지](../calculus/07-series-and-integration.md)를 사인과 코사인에 적용하면 어느 차수에서도 도함수 절댓값이 1 이하이므로 오차가 0으로 간다. 사인을 차례로 미분하면 코사인, 음의 사인, 음의 코사인, 다시 사인이 된다. 원점의 값은 0, 1, 0, −1 순으로 반복된다. 코사인은 한 칸 뒤에서 출발한다. 그래서

~~~math
\sin\theta=\theta-\frac{\theta^3}{3!}+\frac{\theta^5}{5!}-\cdots,\qquad
\cos\theta=1-\frac{\theta^2}{2!}+\frac{\theta^4}{4!}-\cdots .
~~~

복소수 $z$에는 $\sum_{n=0}^{\infty}z^n/n!$로 지수함수를 **정의**한다. 각 항의 크기를 합한 급수는 실수 $e^{|z|}$로 수렴하므로 짝수항과 홀수항을 따로 모을 수 있다. $z=i\theta$를 넣으면 $i^{2k}=(-1)^k$, $i^{2k+1}=i(-1)^k$다. 따라서

~~~math
e^{i\theta}=\left(1-\frac{\theta^2}{2!}+\cdots\right)
+i\left(\theta-\frac{\theta^3}{3!}+\cdots\right)
=\cos\theta+i\sin\theta .
~~~

이것이 오일러 공식이다. 크기는 $\sqrt{\cos^2\theta+\sin^2\theta}=1$이다. 두 각에 대한 식을 곱해 실수부와 허수부를 나누면 [덧셈정리](../geometry/02-unit-circle-and-identities.md)에 의해 각이 더해진다. 따라서 0이 아닌 복소수를 $r e^{i\theta}$로 쓰면 곱에서 크기는 곱하고 위상은 더한다. 위상은 $2\pi$의 정수배만큼 차이가 나도 같은 점이다. 0에서는 위상을 하나로 정할 수 없다.

~~~math
e^{i\theta}(x+iy)
=(x\cos\theta-y\sin\theta)+i(x\sin\theta+y\cos\theta)
~~~

두 좌표가 실수 회전행렬의 두 행과 일치한다. 계산할 때는 실수 두 개를 한 쌍으로 보관해도 된다.

<br>

## RoPE에서 상대 위치가 나오는 이유

위치 m에 있는 query q를 R(mω), 위치 n의 key k를 R(nω)로 회전하면 내적은 qᵀR(mω)ᵀR(nω)k=qᵀR((n-m)ω)k다. R은 해당 각도의 회전행렬, ω는 성분쌍의 위치당 각도다. 상대 위치 차가 나타나는 이유다. 실제 RoPE는 여러 주파수 쌍과 모델별 scaling을 사용한다. 물리 신호의 Hz와 위치당 각도 단위를 혼동하지 않는다.

원전: [RoFormer](https://arxiv.org/abs/2104.09864).

<br>

<!-- lesson-nav:start -->
[상위 목차](README.md) · [다음: 푸리에 분석과 표본화](02-fourier-and-sampling.md)
<!-- lesson-nav:end -->
