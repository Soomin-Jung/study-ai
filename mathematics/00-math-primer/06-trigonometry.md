# 각도, 삼각함수와 주기

[수학 목차](../README.md)

<br>

## 길이의 비율에서 함수가 나온다

직각삼각형에서 한 각 θ(세타)에 대해 빗변 길이를 r, 인접한 변을 x, 맞은편 변을 y라 하자. sin θ=y/r, cos θ=x/r, tan θ=y/x(x≠0)이다. 삼각형 전체를 두 배 확대해도 비율은 그대로이므로 각도에 대한 함수다.

단위원은 반지름이 1인 원이다. 원점에서 각 θ만큼 회전한 점의 좌표는 (cos θ,sin θ)다. 피타고라스 정리 x²+y²=1에서 sin²θ+cos²θ=1을 얻는다. 이 정의는 직각삼각형의 범위를 넘어 음의 각과 90도를 넘는 각에도 적용된다.

<br>

## 라디안은 왜 필요한가

라디안(radian)은 호의 길이 s를 반지름 r로 나눈 각도다. 한 바퀴의 호 길이 2πr을 r로 나누면 2π rad=360°다. 따라서 90°=π/2 rad, 180°=π rad다. 미분과 복소지수의 표준 수식에서 각도는 라디안이다.

![사인 곡선](../assets/math-review-sin.svg)

![코사인 곡선](../assets/math-review-cos.svg)

각도 0에서 cos=1, sin=0이다. π/2에서 cos=0, sin=1이다. 2π를 더하면 원 위의 같은 점에 돌아오므로 주기는 2π다.

<br>

## 회전과 신호의 연결

~~~math
\begin{bmatrix}x'\\y'\end{bmatrix}
=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
~~~

θ=π/2이면 (x,y)→(-y,x)다. 길이는 그대로다. 이 회전은 위치 임베딩의 기초다. 시간 t(초), 주파수 f(Hz), 위상 φ(rad)일 때 sin(2πft+φ)는 초당 f번 반복한다. 주파수와 각주파수 ω=2πf를 구분한다.

[회전과 RoPE](../03-linear-algebra.md) · [푸리에 분석](../engineering-math/02-fourier-and-sampling.md).


[기하학과 삼각함수](../geometry/README.md)에서 특수각, 탄젠트, 역삼각함수, 진폭·주기·위상별 그래프를 이어 읽는다.

<br>

<!-- lesson-nav:start -->
[이전: 수열과 급수](09-sequences-and-series.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
