# 로그의 다양한 형태: ln x, -ln x, ln(-x)는 무엇이 다른가

[수학 목차](../README.md) · [단원 목차](README.md)

<br>

## 1. 먼저 자연로그의 기준 그래프

ln x는 e의 몇 제곱이 x인지 구한다. 0<x<1에서 음수, x=1에서 0, x>1에서 양수다. 그래프는 증가하지만 기울기는 점점 작아진다. 유한 실수 범위에서 x=0에는 로그가 정의되지 않는다.

![ln x와 -ln x](../assets/atlas-log-negative.svg)

-ln x는 계산한 출력에 -1을 곱한다. 정의역은 동일한 x>0이고 그래프는 x축 대칭이다. ln x가 증가하는 동안 -ln x는 감소한다.

| x | ln x | -ln x |
|---:|---:|---:|
| 0.01 | -4.6052 | 4.6052 |
| 0.1 | -2.3026 | 2.3026 |
| 0.5 | -0.6931 | 0.6931 |
| 1 | 0 | 0 |
| 2 | 0.6931 | -0.6931 |
| e | 1 | -1 |

0<p≤1을 확률의 영역으로 선택하면 -ln p는 항상 0 이상이다. p가 1이면 손실 0, p가 0.01이면 약 4.6052다. p→0⁺에서 발산하지만 p=0에 유한한 값을 배정한 것은 아니다.

![확률 구간에서의 음의 로그 손실](../assets/atlas-log-loss.svg)

<br>

## 2. 음수 부호의 위치에 따라 정의역부터 달라진다

![ln x와 ln(-x)](../assets/atlas-log-input-negative.svg)

ln(-x)는 로그를 취하기 전에 x의 부호를 바꾼다. -x>0이어야 하므로 정의역은 x<0이다. ln(-2)는 실수에서 정의되지 않지만 x=-2를 ln(-x)에 대입하면 ln 2≈0.6931이다. ln(-x)는 ln x의 y축 대칭이다. -ln x와 다르다.

ln|x|는 양쪽 정의역 x≠0을 갖는다. x>0에서는 ln x, x<0에서는 ln(-x)와 같다.

![ln |x|](../assets/atlas-log-abs.svg)

<br>

## 3. 곱셈의 위치

![ln x와 2ln x](../assets/atlas-log-output-scale.svg)

2ln x는 출력의 크기를 두 배로 만든다. ln(x²)=2ln x는 x>0에서 성립한다. 음수 x까지 포함하면 ln(x²)=2ln|x|이다(x≠0).

![ln x와 ln(2x)](../assets/atlas-log-input-scale.svg)

ln(2x)는 입력이 두 배가 된다. 로그의 곱 법칙에서 ln(2x)=ln x+ln2이므로 이 경우 가로 압축이 세로 이동과 동일한 모양을 만든다. x=1에서 ln(2)=0.6931이다. 2ln x는 x=1에서 0이다.

<br>

## 4. 이동과 밑

![ln x와 ln(x-1)](../assets/atlas-log-horizontal.svg)

ln(x-1)은 오른쪽으로 1 이동한다. 정의역 x>1, 점근선 x=1, 영점 x=2다.

![ln x와 ln x+1](../assets/atlas-log-vertical.svg)

ln x+1은 위로 1 이동한다. 정의역과 점근선은 동일하며 영점은 x=e⁻¹이다.

![밑 2, e, 10의 동일 축 비교](../assets/atlas-log-bases.svg)

log₂x=ln x/ln2, log₁₀x=ln x/ln10이므로 같은 입력에서 값이 달라지는 이유는 세로 배율이 달라지기 때문이다. x=1에서 세 함수가 만난다. 0<b<1인 밑에서는 ln b<0이므로 그래프가 반전된 감소 함수다. 특히 log_(1/e)x=-ln x다.

<br>

## 5. ln(1+x)가 왜 자주 등장하는가

![ln(1+x)와 x의 비교](../assets/atlas-log1p.svg)

정의역은 x>-1이다. x=0에서 둘 다 0이며 x가 0 근처에서는 ln(1+x)≈x이다. 예: x=0.01이면 ln(1.01)≈0.00995033이다. 작은 값을 1에 더할 때 반올림으로 그 변화가 사라질 수 있어 Python의 math.log1p(x)는 이를 고려해 계산한다. 수학식은 같고 수치 구현이 다르다.

<br>

## 비교표

| 식 | 정의역 | 성질 |
|---|---|---|
| ln x | x>0 | 증가 |
| -ln x | x>0 | 감소, 확률에서 음의 로그 손실 |
| ln(-x) | x<0 | 감소 |
| ln abs(x) | x≠0 | 양쪽 대칭 |
| ln(2x) | x>0 | ln x+ln2 |
| 2ln x | x>0 | 출력 2배 |
| ln(x-1) | x>1 | 오른쪽 이동 |
| ln(1+x) | x>-1 | 왼쪽 이동 |

미분에서 위 그래프의 기울기를 다시 읽는다. [지수·로그의 미적분](../calculus/06-exp-log-calculus.md).

<br>

<!-- lesson-nav:start -->
[이전: 함수의 변환: 부호, 크기, 이동](10-function-transformations.md) · [상위 목차](README.md) · [다음: 성장률, 로그 축과 점근적 크기](12-growth-and-inverse-scales.md)
<!-- lesson-nav:end -->
