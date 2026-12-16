# 연립방정식, 소거법과 행렬의 구조

<br>

## 여러 조건을 동시에 만족시키는 문제

x+y=5와 2x-y=1을 동시에 만족시키는 x,y를 찾는다. 두 식을 더하면 3x=6, x=2이고 y=3이다. 이를 행렬로 쓰면

~~~math
\begin{bmatrix}1&1\\2&-1\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
=\begin{bmatrix}5\\1\end{bmatrix}
~~~

이다. A x=b에서 A는 계수, x는 미지수, b는 결과다. 행렬과 오른쪽 값을 한 표로 모은 것을 첨가행렬(augmented matrix)이라 한다.

<br>

## 가우스 소거법

첫 행에서 x의 계수가 1이므로 두 번째 행에서 첫 행의 2배를 빼면 x가 사라진다.

~~~math
\left[\begin{array}{cc|c}1&1&5\\2&-1&1\end{array}\right]
\longrightarrow
\left[\begin{array}{cc|c}1&1&5\\0&-3&-9\end{array}\right]
~~~

둘째 행에서 y=3, 첫째 행에서 x=2를 얻는다. 행 교환, 0이 아닌 상수로 행을 곱하기, 다른 행의 배수를 더하기는 해 집합을 유지한다. 소거 중 0이 아닌 기준 계수를 pivot(피벗)이라 한다.

<br>

## 해가 하나가 아닐 때

x+y=2와 2x+2y=4는 같은 조건이라 해가 무한히 많다. x+y=2와 2x+2y=5는 서로 모순되어 해가 없다. 소거하면 각각 0=0과 0=1인 행이 생긴다. 미지수가 두 개여도 독립 조건이 두 개가 아닐 수 있다. 이 개념이 rank와 null space로 이어진다.

<br>

## 정확히 맞지 않는 데이터와 최소제곱

측정값이 (x,y)=(1,2),(2,3),(3,5)이고 원점을 지나는 직선 y=wx를 맞추려면 어느 w도 세 점을 모두 만족시키지 못한다. 오차의 제곱합 L(w)=(w-2)²+(2w-3)²+(3w-5)²를 최소화한다. 전개하면 14w²-46w+38이다. 완전제곱 또는 미분으로 w=46/28=23/14≈1.643을 얻는다.

행렬 형태에서 최소제곱의 정상방정식은 AᵀAx=Aᵀb다. 이는 잔차가 A의 열공간과 직교한다는 조건이다. 실제 수치 계산에서는 조건수 악화를 피하기 위해 QR이나 SVD 기반 solver를 사용하는 경우가 많다. [수치해석](../engineering-math/04-numerical-precision.md).

<br>

<!-- lesson-nav:start -->
[이전: 행렬곱](02-matrix-as-map.md) · [상위 목차](README.md) · [다음: 기저와 역행렬](04-basis-and-inverse.md)
<!-- lesson-nav:end -->
