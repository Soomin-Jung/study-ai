# 연립일차방정식에서 해가 하나로 정해지는 조건

$x+y=5$에서 $x$를 하나 고르면 $y=5-x$가 정해진다. 그런데 $x$를 고를 근거는 아직 없다. 식을 하나 더 추가하면 항상 두 수를 결정할 수 있을까?

<br>

## 왜 한 식을 남기고 다른 식을 바꾸는가

여러 **일차방정식(linear equation)**을 동시에 만족해야 하는 문제를 **연립일차방정식(system of linear equations)**이라 한다. **해(solution)**는 순서쌍(ordered pair) $(x,y)$다. 두 등식을 각각 $E_1,E_2$라 쓰고 다음처럼 바꾼다.

~~~math
\begin{cases}x+y=5\\2x-y=1\end{cases}
\quad\iff\quad
\begin{cases}x+y=5\\3x=6.\end{cases}
~~~

둘째 줄을 $E_1+E_2$로 바꾸어 $y$를 없앴다. 이 **소거법(elimination)**이 안전한 까닭은 바뀐 둘째 줄에서 남겨 둔 첫째 줄을 빼면 원래 둘째 줄을 복원할 수 있어서다. 합만 남기면 $(2,100)$까지 통과한다. 복원할 줄이 사라졌기 때문이다.

$3x=6$에서 $x=2$, 이를 첫 줄에 넣는 **역대입(back substitution)**으로 $y=3$을 얻는다. 원래 두 줄에서 $2+3=5$, $4-3=1$이다. 처음부터 $y=5-x$를 둘째 줄에 넣는 **대입법(substitution method)**도 $2x-(5-x)=1$을 거쳐 같은 $3x=6$에 이른다.

![두 직선이 한 점에서 만나거나 평행하거나 일치하는 세 경우](../assets/algebra-systems.svg)

세 그림에서 파란 직선은 $x+y=5$로 고정했다. 왼쪽의 교점(intersection point)은 두 식을 동시에 만족하는 점이다. 가운데는 $2x+2y=8$이므로 첫째 식의 두 배와 비교하면 $10=8$이라는 모순이 남는다. 오른쪽은 $2x+2y=10$이므로 $0=0$만 남는다. 이 경우 모든 실수(real number) $t$에 대해 $(t,5-t)$가 해다. $t$처럼 임의로 고를 수 있는 문자를 **자유변수(free variable)**라 한다.

<br>

## 소거 후 남는 계수는 왜 두 번 나타나는가

실수 계수(coefficient) $a,b,c,d$와 오른쪽 값 $u,v$로 $E_1: ax+by=u$, $E_2: cx+dy=v$를 쓰자. 어느 계수가 0인지 아직 모르므로 먼저 곱하고 뺀다.

~~~math
\begin{aligned}
dE_1-bE_2&:\quad (ad-bc)x=du-bv,\\
aE_2-cE_1&:\quad (ad-bc)y=av-cu.
\end{aligned}
~~~

곱의 순서를 바꿀 수 있어 $db-bd=ac-ca=0$이다. 두 방향으로 소거했을 때 남는 공통값 $\Delta=ad-bc$가 이 두 줄의 **행렬식(determinant)**이다. 앞 장의 판별식(discriminant)과는 기호만 같다.

$\Delta\ne0$이면 어떤 해도 $x=(du-bv)/\Delta,\ y=(av-cu)/\Delta$여야 한다. 이것은 아직 후보가 하나뿐임을 보였다. 실제로 해인지도 확인하자.

~~~math
\begin{aligned}
ax+by&=\frac{adu-abv+abv-bcu}{\Delta}=u,\\
cx+dy&=\frac{cdu-bcv+adv-cdu}{\Delta}=v.
\end{aligned}
~~~

따라서 해가 정확히 하나다. $b$나 $d$가 0인 수직선도 기울기(slope)를 구할 필요 없이 처리된다.

<br>

## 행렬식이 0이면 원래 줄로 돌아간다

첫 줄의 $a\ne0$이라면 $\Delta=0$에서 $d=bc/a$다. 따라서 둘째 줄의 왼쪽은 첫째 줄의 $c/a$배다. 오른쪽도 $v=(c/a)u$이면 같은 조건이고, 다르면 해가 없다. $a=0,b\ne0$이면 $-bc=0$이므로 $c=0$이다. 이때는 $d/b$배인지 검사한다.

첫 줄이 $0x+0y=u$인 경우는 직선을 나타내지 않는다. $u\ne0$이면 즉시 모순이고 $u=0$이면 그 줄을 버린다. 둘째 줄도 같은 방식으로 검사해 조건이 하나도 남지 않으면 평면 전체가 해다. 두 줄 모두 $0x+0y=1$이면 위 소거식의 두 오른쪽이 모두 0이어도 원래 식에는 해가 없다. 이것이 $\Delta=0$에서 소거식만으로 결론을 내릴 수 없는 이유다.

[선형대수(linear algebra)의 연립방정식](../linear-algebra/07-linear-systems.md)에서는 줄을 교환하고, 0이 아닌 수를 곱하고, 다른 줄의 배수를 더하는 세 연산으로 미지수가 더 많은 경우를 푼다. 세 연산 모두 어떤 줄을 어떻게 되돌릴지 말할 수 있다.

<br>

<!-- lesson-nav:start -->
[이전: 분모와 근호](02a-domain-and-sign.md) · [상위 목차](README.md) · [다음: 함수와 역함수](03-functions-and-inverses.md)
<!-- lesson-nav:end -->
