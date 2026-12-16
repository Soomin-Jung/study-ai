# 미분 공식은 어떻게 유도되는가

[수학 목차](../README.md)

<br>

## 거듭제곱, 합, 곱

양의 정수 n에서 (x+h)^n을 전개하면 x^n+nx^(n-1)h+나머지 h² 이상의 항이다. 차를 h로 나누고 h→0을 취하면 (x^n)'=nx^(n-1)이다. n=0은 상수의 미분 0으로 별도 확인한다. 실수 지수로 확장할 때 일반적으로 x>0이라는 정의역을 확인한다.

극한의 선형성으로 (af+bg)'=af'+bg'를 얻는다. 곱의 변화는 f(x+h)g(x+h)-f(x)g(x)이며, 중간에 f(x+h)g(x)를 더하고 빼면

다음처럼 하나씩만 변하는 두 차이가 생긴다. $f,g$가 $x$에서 미분 가능하고 $h\ne0$이라고 하자.

~~~math
\begin{aligned}
&\frac{f(x+h)g(x+h)-f(x)g(x)}h\\
&=f(x+h)\frac{g(x+h)-g(x)}h
  +g(x)\frac{f(x+h)-f(x)}h\\
&\longrightarrow f(x)g'(x)+g(x)f'(x).
\end{aligned}
~~~

첫 항에서 $f(x+h)\to f(x)$인 이유는 [미분 가능하면 연속](01-derivative.md)이기 때문이다. 이것이 곱의 미분법(product rule)이다. $f=g=x$이면 두 항이 각각 $x$여서 합이 $2x$다. 도함수끼리 곱하면 1이 되어 틀린다.

이제 $g(x)\ne0$을 더 가정한다. 연속이므로 $|g(x+h)-g(x)|<|g(x)|/2$인 충분히 작은 $h$에서는 $g(x+h)$도 0이 아니다. 역수(reciprocal)의 차를 통분한다.

~~~math
\frac{1/g(x+h)-1/g(x)}h
=-\frac{1}{g(x+h)g(x)}\frac{g(x+h)-g(x)}h
\longrightarrow-\frac{g'(x)}{g(x)^2}.
~~~

$f/g=f\cdot(1/g)$에 방금 구한 두 공식을 쓰면 $f'/g-fg'/g^2=(f'g-fg')/g^2$다. 이 몫의 미분법(quotient rule)은 분모가 0인 점에서 약분이 가능해도 그 점의 도함수를 보장하지 않는다.

<br>

## 라디안이 삼각함수의 도함수에 들어가는 이유

$0<h<\pi/2$에서 반지름 1인 원의 중심과 호의 두 끝을 이은 삼각형은 부채꼴 안에 있다. 시작점의 접선과 끝 반지름의 연장선으로 만든 삼각형은 부채꼴을 포함한다. 밑변을 시작 반지름으로 놓으면 두 높이는 $\sin h,\tan h$다. 부채꼴의 넓이는 원 전체 넓이 $\pi$의 $h/(2\pi)$배다. 따라서

~~~math
\frac{\sin h}{2}\le\frac h2\le\frac{\tan h}2
\quad\Longrightarrow\quad
\cos h\le\frac{\sin h}h\le1.
~~~

$|\sin h|\le |h|$이고 $1-\cos h=\sin^2 h/(1+\cos h)$이므로 원점 근방에서 $0\le1-\cos h\le h^2$다. 사인의 홀대칭과 코사인의 짝대칭으로 음수 쪽도 같은 경계를 얻는다. 따라서 $\sin h/h$는 1로, $(\cos h-1)/h$는 0으로 간다.

[덧셈정리](../geometry/02-unit-circle-and-identities.md)로 차분을 두 항으로 나누면

~~~math
\begin{aligned}
\frac{\sin(x+h)-\sin x}h
&=\sin x\frac{\cos h-1}h+\cos x\frac{\sin h}h,\\
\frac{\cos(x+h)-\cos x}h
&=\cos x\frac{\cos h-1}h-\sin x\frac{\sin h}h.
\end{aligned}
~~~

따라서 도함수는 차례로 $\cos x,-\sin x$다. 몫의 미분에서 탄젠트의 도함수는 $(\cos^2x+\sin^2x)/\cos^2 x=1/\cos^2x$이고 분모가 0인 점은 제외한다. 거꾸로 $\sin x$의 원시함수는 $-\cos x$, $\cos x$의 원시함수는 $\sin x$다. 각 식에 임의의 상수를 더해도 된다.

각도가 도 단위 $d$라면 입력을 $\pi d/180$으로 바꿔야 한다. 연쇄법칙에 따라 $\sin(\pi d/180)$의 도함수에는 $\pi/180$이 곱해진다. 라디안은 처음 넓이 비교에서 바로 계수가 1이 되는 단위다.

<br>

## 지수함수의 미분을 사용하는 순서

아래 응용에서는 $(e^x)'=e^x$를 미리 사용한다. 이 성질은 초기값까지 지정해야 함수를 결정한다. [적분](03-integral.md)을 거쳐 [자연로그와 역함수의 미분](06-exp-log-calculus.md)에서 이 공식을 전제하지 않고 증명한다.

<br>

## 활성화 함수의 미분

σ(x)=(1+e^(-x))^(-1)에 역수와 연쇄법칙을 적용하면 σ'=e^(-x)/(1+e^(-x))²=σ(1-σ)다. SiLU=xσ(x)는 곱의 법칙으로 σ+xσ'가 된다. GELU=xΦ(x)는 Φ가 정규밀도의 누적함수이므로 Φ'=φ이고, GELU'=Φ+xφ다. 이 관계는 다음 장의 적분과 기본정리를 읽은 뒤 이해할 수 있다. 처음에는 σ와 SiLU의 미분을 익히는 것으로 충분하다. [활성화 함수](../activations/README.md).

<br>

## 미분 불가능한 점

|x|에서 x=0의 오른쪽 차분은 1, 왼쪽은 -1이다. 두 극한이 달라 도함수가 없다. ReLU도 마찬가지다. 자동미분 라이브러리는 특정 값을 선택할 수 있지만 그것이 고전적 도함수가 새로 존재한다는 뜻은 아니다.

참고: [OpenStax Calculus](https://openstax.org/details/books/calculus-volume-1).

<br>

<!-- lesson-nav:start -->
[이전: 연쇄법칙](02-chain-rule.md) · [상위 목차](README.md) · [다음: 적분](03-integral.md)
<!-- lesson-nav:end -->
