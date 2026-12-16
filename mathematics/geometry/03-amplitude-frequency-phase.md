# 진폭, 주기, 위상과 파형 변형

[수학 목차](../README.md) · [단원 목차](README.md)

<br>

## 먼저 기준 함수

y=sin x는 x가 라디안일 때 x=0에서 0, π/2에서 1, π에서 0, 3π/2에서 -1, 2π에서 0이다. 입력과 출력의 단위를 구분한다.

<br>

## 1. 함수 바깥에 숫자를 곱하면 진폭이 달라진다

![sin x와 2sin x](../assets/atlas-sin-amplitude.svg)

y=2sin x는 모든 출력에 2를 곱한다. x=π/2에서 1→2, 3π/2에서 -1→-2다. 주기와 영점은 그대로다.

![sin x와 0.5sin x](../assets/atlas-sin-half-amplitude.svg)

0.5sin x는 높이가 절반이다. y=-sin x는 위아래를 반전한다. sin의 홀함수 성질 때문에 -sin x와 sin(-x)는 같은 그래프지만 일반 함수에서는 다르다.

![sin x와 -sin x](../assets/atlas-sin-negative.svg)

<br>

## 2. 함수 안에 숫자를 곱하면 주기가 달라진다

![sin x와 sin 2x](../assets/atlas-sin-frequency.svg)

sin(2x)는 x=π/4에서 sin(π/2)=1이다. 원래 sin은 π/2에서 1이므로 두 배 빠르게 한 주기를 돈다. 주기는 π이고 진폭은 1이다.

![sin x와 sin(x/2)](../assets/atlas-sin-half-frequency.svg)

sin(x/2)는 x=π에서 최대 1이고 주기는 4π다. 괄호 안의 곱셈과 괄호 밖의 곱셈을 구분한다.

<br>

## 3. 좌우 이동과 상하 이동

![sin x와 sin(x-pi/2)](../assets/atlas-sin-phase.svg)

sin(x−π/2)는 오른쪽으로 π/2 이동한다. x=π/2를 넣어야 안쪽이 0이 된다. 반대로 sin(x+π/2)는 왼쪽으로 이동하며 cos x와 같다.

![sin x와 sin x+1](../assets/atlas-sin-offset.svg)

sin x+1은 출력에 1을 더하므로 중심선이 y=1이고 범위는 [0,2]다. 진폭은 여전히 1이다.

<br>

## 4. 모든 변화가 결합되면

~~~math
y=A\sin(\omega x+\phi)+C
~~~

A는 진폭 계수(실제 진폭 |A|), ω는 각주파수, φ는 위상, C는 중심선이다. A와 ω가 0이 아니면 주기는 2π/|ω|, 좌우 이동량은 -φ/ω, 범위는 [C-|A|,C+|A|]다. A=0 또는 ω=0이면 상수 함수가 되어 양의 최소 주기는 없다.

한 주기 $T$가 지나면 안쪽 각의 변화 $\omega T$는 한 바퀴의 정수배여야 한다. 가장 작은 양의 $T$를 원하므로 $\omega$가 음수일 때는 $-2\pi$가 되는 시간을 택한다. 한편 $\omega x+\phi=\omega(x+\phi/\omega)$이므로 초기 위상 $\phi$는 각이고 이동량은 입력 단위인 $-\phi/\omega$다. 이동량에 주기의 정수배를 더해도 같은 그래프를 얻는다. $\omega=0$이면 값은 $A\sin\phi+C$이므로 중심선 $C$와 다를 수 있다.

최고점과 최저점은 사인값이 1과 −1일 때다. $A<0$이면 두 역할이 교환된다. $\omega<0$이면 같은 각을 거꾸로 지난다. $A\omega\ne0$에서 영점은 $\sin(\omega x+\phi)=-C/A$를 푼다. 오른쪽의 절댓값이 1을 넘으면 없고, 1이면 한 주기에 한 번 축에 닿으며, 1 미만이면 두 번 가로지른다. $\alpha=\arcsin(-C/A)$가 존재한다면 각은 $\alpha+2k\pi$ 또는 $\pi-\alpha+2k\pi$다. 여기서 $k$는 임의의 정수다. 각각에서 $\phi$를 빼고 $\omega$로 나누면 입력 위치를 얻는다. [역삼각함수](04-inverse-trigonometry.md)에서 두 갈래가 나오는 이유를 다룬다.

예를 들어 y=2sin(2x−π/2)+1은 진폭 2, 주기 π, 오른쪽 π/4 이동, 중심선 1이다. x=π/4에서 y=1, x=π/2에서 y=3이다.

![여러 변형을 동시에 적용](../assets/atlas-sin-combined.svg)

이 예의 영점은 $\sin(2x-\pi/2)=-1/2$에서 얻는다. 안쪽 각이 $-\pi/6$ 또는 $7\pi/6$이므로 $0\le x<\pi$에서는 $x=\pi/6,5\pi/6$이다. $x=0$과 $\pi$에서 최솟값 −1로 돌아온다. 그림에서는 최댓값 3과 최솟값 −1의 중간인 1이 중심선이다.

시간 t가 초라면 ω=2πf이며 f는 Hz다. 실제 통신의 전압 파형은 여러 주파수 성분과 변조, 손실을 포함하므로 단일 사인파와 동일하지 않다. [푸리에 분석](../engineering-math/02-fourier-and-sampling.md) · [물리 신호](../../hardware/interconnect/01-signals-and-links.md).

<br>

## 코사인은 최고점으로 이동을 추적한다

![같은 축에서 코사인의 배율, 반사, 주기, 두 위상 방향과 중심선 비교](../assets/lesson-cos.svg)

실선은 모두 $\cos x$다. 각 패널의 점선이 제목의 함수다. 첫 행의 $2\cos x$와 $0.5\cos x$는 원점에서 높이가 각각 2와 1/2이지만 처음 0을 만나는 양의 각은 모두 $\pi/2$다. 둘째 행 왼쪽의 $-\cos x$는 원점에서 최솟값을 갖는다. $\cos(-x)=\cos x$라서 입력 부호를 바꿔서는 이 모양을 만들 수 없다.

둘째 행 오른쪽의 $\cos(2x)$는 원점에서 시작해 $\pi/4$에서 0, $\pi/2$에서 −1, $\pi$에서 다시 1이다. 셋째 행 왼쪽의 $\cos(x/2)$는 $\pi$에 와서야 0이다. 주기가 $4\pi$이므로 그림에는 반 주기만 담겼다.

$\cos(x-\pi/2)=\sin x$와 $\cos(x+\pi/2)=-\sin x$는 모두 원점에서 0이지만 전자는 오른쪽으로 올라가고 후자는 내려간다. 마지막 $\cos x+1$은 높이가 0부터 2까지다. 바닥이 가로축에 닿지만 그 아래로 내려가지 않는다.

<br>

## 탄젠트는 끊기는 위치부터 옮긴다

![탄젠트에서 입력 배율과 위상에 따른 점근선 이동](../assets/lesson-tan.svg)

$A,\omega$가 0이 아닐 때 $A\tan(\omega x+\phi)+C$에서 분모가 사라지는 입력은

~~~math
x=\frac{\pi/2+k\pi-\phi}{\omega},\qquad k\in\mathbb Z.
~~~

인접한 두 점근선의 간격은 $\pi/|\omega|$이며 한 주기다. 각 가지의 값이 실수 전체라서 유한한 진폭이 없다. 그림 둘째 줄의 $\tan(2x)$는 $\pi/4+k\pi/2$에서 끊긴다. 셋째 줄에서는 오른쪽으로 $\pi/4$만큼 이동해 원점도 점근선이 된다. 빨간 점선은 출력이 아니며, 위아래가 잘린 것은 표시 범위를 −5에서 5로 고정했기 때문이다. $\omega=0$일 때도 $\cos\phi=0$이면 원래 식은 정의되지 않는다.

<br>

<!-- lesson-nav:start -->
[이전: 단위원, 특수각과 삼각함수 관계식](02-unit-circle-and-identities.md) · [상위 목차](README.md) · [다음: 역삼각함수와 각도 복원](04-inverse-trigonometry.md)
<!-- lesson-nav:end -->
