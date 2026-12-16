# 함수의 모양과 도함수 읽기

[수학 목차](../README.md) · [미분](01-derivative.md)

<br>

## 함수값과 기울기는 서로 다른 양이다

f(x)=x²에서 f(-2)=4이지만 f'(-2)=-4다. 높이가 양수라고 증가하는 것은 아니다. x가 증가할 때 왼쪽에서는 높이가 감소하고 오른쪽에서는 증가한다.

![제곱 함수](../assets/atlas-derivative-square.svg)

![제곱 함수의 도함수](../assets/atlas-derivative-square-slope.svg)

x=0에서 접선의 기울기는 0이다. f''(x)=2>0이므로 기울기가 계속 증가하며 그래프는 볼록하다.

<br>

## 지수와 로그의 변화율

![지수함수 e^x와 도함수](../assets/atlas-derivative-exp.svg)

e^x는 현재 함수값과 기울기가 같다. x=0에서 값과 기울기는 1이다. 값이 커질수록 같은 입력 변화에서 더 빠르게 커진다.

![자연로그의 도함수와 음의 자연로그의 도함수](../assets/atlas-derivative-log.svg)

ln x의 도함수는 1/x, -ln x의 도함수는 -1/x다. x>0에서 전자는 양수, 후자는 음수다. 확률 p가 매우 작을 때 -ln p의 기울기 절댓값이 큰 이유다. x=0에서는 두 함수 모두 정의되지 않는다.

<br>

## 계수가 미분에도 영향을 준다

y=A sin(ωx+φ)+C이면 연쇄법칙으로 y'=Aω cos(ωx+φ)이다. C는 상수라 사라진다. 진폭 |A|를 두 배로 하거나 각주파수 ω를 두 배로 하면 기울기 최대 크기도 두 배로 커진다.

![sin 2x와 그 도함수](../assets/atlas-derivative-sin2.svg)

sin(2x)의 도함수는 2cos(2x)다. sin(2x) 자체는 -1~1이지만 도함수는 -2~2다. 함수의 범위와 기울기의 범위를 구별한다.

<br>

## 도함수가 0이면 항상 최솟값인가

f(x)=x²에서는 0이 최소, -x²에서는 0이 최대다. x³에서도 x=0의 도함수는 0이지만 함수는 양쪽에서 계속 증가한다. f'=0이라는 조건만으로 최솟값을 단정하지 않는다. [Taylor와 Hessian](05-multivariable-taylor.md).

<br>

<!-- lesson-nav:start -->
[이전: 다변수 미분과 Taylor](05-multivariable-taylor.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
