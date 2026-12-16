# 함수의 변환: 괄호 안과 밖을 구분한다

[수학 목차](../README.md) · [단원 목차](README.md)

<br>

## 하나의 함수에서 여러 모양이 생긴다

기준 함수 f(x)=x²를 생각한다. 함수의 입력을 바꾸는 연산과 출력에 적용하는 연산은 효과가 다르다. 모든 예는 원래 함수와 동일한 축에서 비교한다.

![x²와 -x²](../assets/atlas-square-reflect.svg)

-f(x)는 출력의 부호를 뒤집는다. x=2에서 4였던 값은 -4가 된다. 정의역은 그대로다. f(-x)는 입력의 부호를 바꾸므로 y축 대칭이다. x²는 짝함수라 f(-x)=f(x)여서 이 차이가 눈에 보이지 않는다. 다음 x³+1의 예에서 두 종류의 반사를 구별할 수 있다.

![x³+1과 f(-x)](../assets/atlas-input-reflect.svg)

<br>

## 크기를 바꾼다

![x²와 2x²](../assets/atlas-square-output-scale.svg)

2f(x)는 같은 x에서 y가 두 배다. f(2x)는 x=1에 원래 x=2의 결과를 배치한다. 원래 x에서 발생한 모양이 가로 거리 절반에서 나타나므로 가로 압축이다.

![x²와 f(2x)](../assets/atlas-square-input-scale.svg)

x²에서는 f(2x)=4f(x)여서 가로 압축과 세로 확대가 동일한 포물선으로 표현된다. 일반 함수에는 이런 등식이 성립하지 않는다.

<br>

## 위치를 바꾼다

![x²와 (x-2)²](../assets/atlas-square-horizontal.svg)

f(x-2)는 오른쪽으로 2 이동한다. 원래 입력 0에 있던 최솟값이 x=2에서 나타난다. 괄호 속의 -2를 왼쪽 이동으로 읽으면 안 된다.

![x²와 x²+2](../assets/atlas-square-vertical.svg)

f(x)+2는 위로 2 이동한다. 최솟값의 x좌표는 0인 채로 y값이 2로 바뀐다.

<br>

## 절댓값과 역수는 다른 변환이다

![f(x)=x-1과 |f(x)|](../assets/atlas-absolute.svg)

|f(x)|는 음수 출력만 양수로 뒤집는다. 원래 함수의 양수 부분은 유지한다. f⁻¹(x)는 역함수, 1/f(x)는 역수, -f(x)는 음수 부호를 붙인 값이다. f(x)=2x에서 이 세 가지는 각각 x/2, 1/(2x)(x≠0), -2x다.

<br>

## 일반식의 해석

~~~math
g(x)=A f(B(x-h))+k
~~~

A는 출력 배율, B는 입력 배율, h는 가로 이동, k는 세로 이동이다. B≠0이면 기준점 (u,v)는 (h+u/B, Av+k)로 이동한다. 예를 들어 f의 점 (2,3)이 있고 A=2,B=4,h=1,k=-1이면 (1.5,5)가 된다. A가 0이면 원래 식이 정의되는 곳에서만 값이 k다. $0\ln x$도 음수 입력까지 정의되지는 않는다. B가 0이면 원래 정의역에 0이 포함될 때 상수 함수가 된다. 정의역은 B(x-h)가 원래 함수의 정의역에 속해야 한다.

이 원리를 [로그의 변환](11-log-transformations.md)과 [삼각함수의 진폭·주기·위상](../geometry/03-amplitude-frequency-phase.md)에 적용한다.

<br>

<!-- lesson-nav:start -->
[이전: 로그의 실제 사용](09-logarithms-in-ai.md) · [상위 목차](README.md) · [다음: 로그의 다양한 형태와 그래프](11-log-transformations.md)
<!-- lesson-nav:end -->
