# 단위원, 특수각과 삼각함수 관계식

[수학 목차](../README.md) · [단원 목차](README.md)

## 각도를 수로 표현한다

180°=π rad이다. 30°=π/6, 45°=π/4, 60°=π/3이다. 단위원 위 점 P=(cos θ,sin θ)는 x축 양의 방향에서 반시계로 θ만큼 회전한 점이다. 음수 각도는 시계 방향이다.

![단위원의 여러 각도](../assets/atlas-unit-circle.svg)

| θ | sin θ | cos θ | tan θ |
|---|---|---|---|
| 0 | 0 | 1 | 0 |
| π/6 | 1/2 | √3/2 | 1/√3 |
| π/4 | √2/2 | √2/2 | 1 |
| π/3 | √3/2 | 1/2 | √3 |
| π/2 | 1 | 0 | 정의되지 않음 |
| π | 0 | -1 | 0 |

45° 직각이등변삼각형에서 두 짧은 변이 1이면 빗변은 √2다. 따라서 sin 45°=cos 45°=1/√2다. 한 변 2인 정삼각형을 반으로 나누면 짧은 변 1, 높이 √3, 빗변 2인 직각삼각형이 되므로 30°,60°의 비율을 얻는다.

<br>

## 사분면과 대칭

첫 사분면에서는 x,y가 모두 양수, 둘째에서는 x 음수 y 양수, 셋째는 둘 다 음수, 넷째는 x 양수 y 음수다. 따라서 sin(−θ)=−sin θ, cos(−θ)=cos θ이다. sin은 홀함수, cos는 짝함수다. 단위원에서 피타고라스 정리로 sin²θ+cos²θ=1이다. sin²θ는 (sin θ)²이지 sin(θ²)가 아니다.

<br>

## 탄젠트와 점근선

tan θ=sin θ/cos θ이다. cos θ=0인 π/2+kπ에서는 정의되지 않는다. 단위원 위 점과 원점을 잇는 직선의 기울기로 이해할 수 있다. sin,cos는 주기 2π, tan은 주기 π다.

![탄젠트의 불연속 구간](../assets/atlas-tan.svg)

그래프의 끊긴 부분을 직선으로 이어서는 안 된다.

<br>

## 덧셈정리

각 a를 회전하고 이어 b만큼 회전하면 a+b의 회전이다. 두 2×2 회전행렬을 곱하면

~~~math
\cos(a+b)=\cos a\cos b-\sin a\sin b,\qquad
\sin(a+b)=\sin a\cos b+\cos a\sin b
~~~

가 나온다. a=b를 대입하면 sin 2a=2sin a cos a, cos 2a=cos²a−sin²a이다. [복소수와 회전](../engineering-math/01-complex-and-rotation.md).

<br>

<!-- lesson-nav:start -->
[이전: 좌표, 거리, 직선과 원](01-coordinate-geometry.md) · [상위 목차](README.md) · [다음: 진폭, 주기, 위상과 파형 변형](03-amplitude-frequency-phase.md)
<!-- lesson-nav:end -->
