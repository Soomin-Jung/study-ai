# 로그 법칙이 허용하는 변형과 해의 보존

$\log_2 8+\log_2 4$를 하나의 로그(logarithm)로 묶으면 그 안에는 12가 들어갈까, 32가 들어갈까? 각 항의 값은 2를 몇 제곱했는지를 뜻한다. 두 **지수(exponent)**를 더하면 원래 두 수에는 어떤 연산을 하게 되는지부터 보자.

<br>

## 법칙을 적용하기 전에 고정할 것

실수(real number) 범위에서 **밑(base)** $b$는 $b>0,\ b\ne1$로 고정한다. **진수(argument)** $A,B$는 각각 양수다. $u=\log_b A,\ v=\log_b B$라고 두면 [로그의 정의](06-logarithms.md)에 의해 $A=b^u,\ B=b^v$다. 이제 [지수법칙(laws of exponents)](05-exponential-growth.md)을 쓰고, 같은 양수를 만드는 지수가 유일하다는 사실로 마지막 열을 읽는다.

| 만들 수 | 지수로 되돌린 식 | 그 수의 로그 |
|---|---|---|
| $AB$ | $b^ub^v=b^{u+v}$ | $\log_b A+\log_b B$ |
| $A/B$ | $b^u b^{-v}=b^{u-v}$ | $\log_b A-\log_b B$ |
| $A^r$ | $(b^u)^r=b^{ur}$ | $r\log_b A$ |

첫 줄이 **곱의 법칙(product rule)**이다. 따라서 첫 질문의 답은 $8\cdot4=32$다. 둘째 줄은 **몫의 법칙(quotient rule)**, 셋째는 **거듭제곱의 법칙(power rule)**이다. $r$은 임의의 실수다. $r=-1$이면 $\log_b(1/A)=-\log_b A$, $r=1/2$이면 $\log_b\sqrt A=(\log_b A)/2$다. $b=2,A=16$이면 각각 $-4$와 2가 된다.

식을 거꾸로 펼칠 때는 **정의역(domain)**이 줄어들 수 있다. $A=B=-2$이면 $\log_2(AB)=2$지만 $\log_2 A$는 정의되지 않는다. 특히 $x\ne0$에서는 $x^2=|x|^2$이고 $|x|>0$이므로

~~~math
\log_b(x^2)=2\log_b|x|.
~~~

오른쪽에서 절댓값(absolute value)을 지울 수 있는 범위는 $x>0$이다. $x=-2$에서 두 표현을 비교하면 사라지는 입력이 보인다. [양쪽 가지의 그림](11-log-transformations.md)도 함께 보자.

<br>

## 합과 차에서는 상대적인 크기를 꺼낸다

$\log_2(2+4)=\log_2 6$은 2와 3 사이지만 $\log_2 2+\log_2 4=3$이다. 차도 $\log_2(8-4)=2$이고 $\log_2 8-\log_2 4=1$이다. 후자는 4로 나눈 결과의 로그다.

합을 다루는 방법은 남아 있다. $A>0$이고 $A+h>0$이면 $A+h=A(1+h/A)$이므로

~~~math
\log_b(A+h)-\log_b A=\log_b\left(1+\frac hA\right).
~~~

$h$는 음수여도 된다. $h=-A$에서는 진수가 0이므로 멈춰야 한다. 10에서 11로 갈 때와 100에서 110으로 갈 때 증가량은 다르지만 **상대 변화율(relative change)** $h/A$는 모두 0.1이다. 따라서 로그값의 차이는 정확히 같다. 이 계산을 [여러 지수의 합](09-logarithms-in-ai.md)에 적용하면 매우 큰 수를 직접 만들 필요가 없다.

<br>

## 밑 변환은 단위 한 칸의 크기를 바꾸는 일이다

다른 유효한 밑 $c$를 정한다. $b$를 한 번 곱하는 일은 $c$를 기준으로 $\log_c b$만큼 지수를 늘리는 일이다. $y=\log_b x$라면 $x=b^y$이고 $x>0$이다. 거듭제곱의 법칙을 쓰면 $\log_c x=y\log_c b$다. $b\ne1$이므로 $\log_c b\ne0$이고 나눌 수 있다. 이 **밑 변환 공식(change-of-base formula)**에서 $\ln$은 [자연로그(natural logarithm)](08-log-bases-and-e.md)다.

~~~math
\log_b x=\frac{\log_c x}{\log_c b}=\frac{\ln x}{\ln b}.
~~~

$\log_2 10\approx2.302585/0.693147\approx3.321928$이다. $2^3<10<2^4$이므로 순서도 맞다. 특히 $\log_b c=1/\log_c b$다. 밑이 서로 다른 두 로그의 합은 먼저 밑을 맞춰야 한다. $\log_2 x+\log_4 x=(1+1/2)\log_2 x$에서 $1/2$가 나오는 이유는 밑 4 한 단계가 밑 2 두 단계이기 때문이다.

<br>

## 미지수가 어느 자리에 있는가

**지수방정식(exponential equation)** $3\cdot2^x=24$는 $2^x=8$로 고립시켜 $x=3$을 얻는다. 같은 밑이 보이지 않아도 $1.2^x=2$에서 양쪽에 자연로그를 적용하면 $x\ln1.2=\ln2$이고 $x\approx3.8018$이다. 이 과정이 양방향인 이유는 양변이 양수이고 자연로그가 **일대일함수(injective function)**이기 때문이다. $2^x=-8$에는 처음부터 실근(real root)이 없다.

**로그방정식(logarithmic equation)** $\log_2(x-1)=3$은 $x>1$에서 $x-1=8$과 동치이므로 $x=9$다. 로그가 여럿이면 각각의 조건을 기록한다.

~~~math
\begin{aligned}
&\log_2 x+\log_2(x-2)=3\\
\iff{}& x>2\quad\text{and}\quad\log_2[x(x-2)]=3\\
\iff{}& x>2\quad\text{and}\quad x(x-2)=8\\
\iff{}& x>2\quad\text{and}\quad(x-4)(x+2)=0.
\end{aligned}
~~~

곱만 보면 $x=-2$도 8을 만든다. 그러나 원래 두 진수는 $-2,-4$다. 따라서 4만 남고 $\log_2 4+\log_2 2=2+1$로 확인된다.

<br>

## 밑이 움직이는 부등식은 두 구간에서 푼다

**로그부등식(logarithmic inequality)** $\log_b x>3$은 $x>0$에서 $\log_b x>\log_b(b^3)$이다. $b>1$이면 증가하므로 $x>b^3$, $0<b<1$이면 감소하므로 $0<x<b^3$이다. $b=2$에서는 $x>8$, $b=1/2$에서는 $0<x<1/8$이다.

이제 $\log_x4>2$에서는 미지수(unknown)가 밑이다. 허용 범위는 $0<x<1$과 $x>1$로 나뉜다. 밑 변환으로 $\ln4/\ln x>2$다.

- $x>1$에서는 $\ln x>0$이므로 $\ln4>2\ln x=\ln(x^2)$다. 따라서 $4>x^2$이고 $1<x<2$다.
- $0<x<1$에서는 $\ln x<0$이므로 $\ln4<\ln(x^2)$여야 한다. $x^2<1$이어서 불가능하다.

$x=1$은 밑이 될 수 없고 $x=2$는 등호를 만든다. 두 끝이 제외되는 이유가 다르다. [부등호와 부호](01-variables-and-expressions.md)에서 배운 원리가 밑의 선택까지 결정한다.

<br>

<!-- lesson-nav:start -->
[이전: 로그의 정의와 그래프](06-logarithms.md) · [상위 목차](README.md) · [다음: 이진 로그, 상용로그, 자연로그](08-log-bases-and-e.md)
<!-- lesson-nav:end -->
