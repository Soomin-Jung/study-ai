# 복소수와 회전

[수학 목차](../README.md) · [삼각함수](../00-math-primer/06-trigonometry.md)

<br>

## 복소수는 두 실수의 구조다

i²=-1인 i를 도입한다. z=a+bi를 복소평면의 (a,b)로 나타내면 크기 |z|=√(a²+b²)이고 켤레(conjugate)는 a-bi다. z z*=a²+b²이다. z≠0일 때 1/z=z*/|z|²로 나눗셈을 정의할 수 있다.

두 수의 곱 (a+bi)(c+di)=(ac-bd)+(ad+bc)i다. i를 곱하면 (a,b)→(-b,a), 즉 90° 회전이다.

<br>

## 오일러 공식

지수, 사인, 코사인의 멱급수에서 e^(iθ)의 짝수 차수는 cos θ, 홀수 차수는 i sin θ가 된다.

~~~math
e^{i\theta}=\cos\theta+i\sin\theta
~~~

따라서 z=r e^(iθ)로 쓰면 복소수 곱셈에서 크기는 곱하고 각도는 더한다. e^(iθ)의 크기는 1이다. 위상 θ는 2π 주기로 같은 점을 나타낸다.

~~~math
e^{i\theta}(x+iy)
=(x\cos\theta-y\sin\theta)+i(x\sin\theta+y\cos\theta)
~~~

이는 실수 2×2 회전행렬과 같다. 복소수 표현이 반드시 복소 dtype으로 계산해야 한다는 뜻은 아니다.

<br>

## RoPE에서 상대 위치가 나오는 이유

위치 m에 있는 query q를 R(mω), 위치 n의 key k를 R(nω)로 회전하면 내적은 qᵀR(mω)ᵀR(nω)k=qᵀR((n-m)ω)k다. R은 해당 각도의 회전행렬, ω는 성분쌍의 위치당 각도다. 상대 위치 차가 나타나는 이유다. 실제 RoPE는 여러 주파수 쌍과 모델별 scaling을 사용한다. 물리 신호의 Hz와 위치당 각도 단위를 혼동하지 않는다.

원전: [RoFormer](https://arxiv.org/abs/2104.09864).

<br>

<!-- lesson-nav:start -->
[상위 목차](README.md) · [다음: 푸리에 분석과 표본화](02-fourier-and-sampling.md)
<!-- lesson-nav:end -->
