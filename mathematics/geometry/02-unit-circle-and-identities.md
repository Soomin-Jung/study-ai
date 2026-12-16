# 단위원, 특수각과 삼각함수 관계식

[수학 목차](../README.md) · [단원 목차](README.md)

<br>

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

사인과 코사인은 모든 실수 각을 받아 −1부터 1까지의 모든 좌표를 지난다. 반 바퀴 뒤에는 두 좌표가 동시에 반대가 되므로 그 비인 탄젠트는 그대로다. $\pi/2$에 왼쪽에서 접근하면 분자는 1에, 분모는 양의 쪽에서 0에 접근한다. 오른쪽에서는 분모만 음의 쪽으로 바뀐다. 따라서 왼쪽 값은 한없이 커지고 오른쪽 값은 한없이 작아진다. 그림의 수직 점선은 두 가지를 나누는 경계다. $-\pi/2$와 $\pi/2$ 사이에서 기울기가 임의의 실수 $m$인 직선 $y=mx$는 원의 오른쪽 반원과 정확히 한 번 만난다. 즉 이 구간 하나에서 탄젠트의 치역이 이미 실수 전체다.

<br>

## 두 번의 회전을 좌표로 계산하기

먼저 각 $a$만큼 회전한 점은 $(\cos a,\sin a)$다. 이 점까지 가는 이동을 가로 성분과 세로 성분으로 나누고 두 이동을 함께 $b$만큼 돌린다. 회전은 평행사변형의 대응 변을 그대로 평행하게 보존하므로 두 이동을 더한 대각선도 같은 각만큼 돌아간다.

오른쪽 한 단위는 $(\cos b,\sin b)$로 간다. 위쪽 한 단위는 여기서 반시계로 90° 더 돌린 $(-\sin b,\cos b)$다. 가로와 세로를 바꾸고 새 가로의 부호를 바꾸는 이유는 오른쪽 방향이 위로, 위쪽 방향이 왼쪽으로 가기 때문이다. 따라서 최종 위치는

~~~math
(\cos a)(\cos b,\sin b)+(\sin a)(-\sin b,\cos b).
~~~

한 번에 $a+b$만큼 돌린 점과 두 좌표가 같아야 한다.

~~~math
\begin{aligned}
\cos(a+b)&=\cos a\cos b-\sin a\sin b,\\
\sin(a+b)&=\sin a\cos b+\cos a\sin b.
\end{aligned}
~~~

$b$를 $-b$로 바꾸면 코사인은 그대로이고 사인만 부호가 바뀐다. 따라서 $\cos(a-b)=\cos a\cos b+\sin a\sin b$, $\sin(a-b)=\sin a\cos b-\cos a\sin b$다. 두 벡터의 내적에서 각의 **차**가 등장하는 근거이기도 하다.

<br>

## 탄젠트의 덧셈정리에서 빠지는 각

탄젠트(tangent)는 세로 좌표와 가로 좌표의 비다. 위 두 덧셈정리(angle addition formulas)로 그 비를 만들고 분자(numerator)와 분모(denominator)를 $\cos a\cos b$로 나눈다.

~~~math
\tan(a+b)=
\frac{\sin a\cos b+\cos a\sin b}
     {\cos a\cos b-\sin a\sin b}
=\frac{\tan a+\tan b}{1-\tan a\tan b}.
~~~

맨 왼쪽부터 $\cos(a+b)\ne0$이 필요하다. 마지막 변형에는 $\cos a\ne0,\cos b\ne0$도 필요하다. $a=b=\pi/4$이면 각 탄젠트는 1이지만 분모는 0이다. 합이 $\pi/2$라서 단위원(unit circle)의 가로 좌표가 0이다. 반대로 $a=\pi/2,b=\pi/4$이면 합의 탄젠트는 $-1$이지만 마지막 식에 $\tan a$를 넣을 수 없다. 이 경우에는 합의 사인과 코사인을 먼저 계산해야 한다.

$b=-a$를 대입할 수 있을 때 분자는 0, 분모는 $1+\tan^2 a$다. 이 분모는 $\sin^2 a+\cos^2 a=1$을 $\cos^2 a$로 나누어 얻는 $1/\cos^2 a$와 같다. [탄젠트의 도함수(derivative)](../calculus/04-derivative-rules.md)에도 같은 식이 등장한다.

<br>

## 배각과 반각에서 부호가 사라지는 단계

$b=a$를 대입하면 $\sin(2a)=2\sin a\cos a$다. 코사인은 $\sin^2 a+\cos^2 a=1$로 한쪽을 없앨 수 있다.

~~~math
\cos(2a)=\cos^2a-\sin^2a
=2\cos^2a-1=1-2\sin^2a.
~~~

$2a=\theta$로 놓고 제곱 항을 한쪽에 모으면

~~~math
\cos^2(\theta/2)=\frac{1+\cos\theta}{2},\qquad
\sin^2(\theta/2)=\frac{1-\cos\theta}{2}.
~~~

제곱근을 취하면 절댓값까지 결정된다. 예컨대 $\theta=3\pi/2$이면 두 제곱이 모두 $1/2$이지만 반각 $3\pi/4$는 둘째 사분면이다. 따라서 코사인은 $-\sqrt2/2$, 사인은 $\sqrt2/2$다. 원래 각에 한 바퀴를 더하면 반각은 반 바퀴 달라지므로 원래 코사인값 하나만으로 두 부호를 복원할 수 없다.

[OpenStax 삼각 항등식 표](https://math.libretexts.org/Workbench/Algebra_and_Trigonometry_2e_%28OpenStax%29/14%3A_Appendix/14.01%3A_Proofs_Identities_and_Toolkit_Functions)에서 합차식의 부호를 대조할 수 있다. 같은 회전을 [복소수의 곱](../engineering-math/01-complex-and-rotation.md)으로도 표현한다.

<br>

<!-- lesson-nav:start -->
[이전: 좌표, 거리, 직선과 원](01-coordinate-geometry.md) · [상위 목차](README.md) · [다음: 진폭, 주기, 위상과 파형 변형](03-amplitude-frequency-phase.md)
<!-- lesson-nav:end -->
