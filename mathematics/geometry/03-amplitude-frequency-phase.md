# 진폭, 주기, 위상과 파형 변형

[수학 목차](../README.md) · [단원 목차](README.md)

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

예를 들어 y=2sin(2x−π/2)+1은 진폭 2, 주기 π, 오른쪽 π/4 이동, 중심선 1이다. x=π/4에서 y=1, x=π/2에서 y=3이다.

![여러 변형을 동시에 적용](../assets/atlas-sin-combined.svg)

시간 t가 초라면 ω=2πf이며 f는 Hz다. 실제 통신의 전압 파형은 여러 주파수 성분과 변조, 손실을 포함하므로 단일 사인파와 동일하지 않다. [푸리에 분석](../engineering-math/02-fourier-and-sampling.md) · [물리 신호](../../hardware/interconnect/01-signals-and-links.md).

<br>

<!-- lesson-nav:start -->
[이전: 단위원, 특수각과 삼각함수 관계식](02-unit-circle-and-identities.md) · [상위 목차](README.md) · [다음: 역삼각함수와 각도 복원](04-inverse-trigonometry.md)
<!-- lesson-nav:end -->
