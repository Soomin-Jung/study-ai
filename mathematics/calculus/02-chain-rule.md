# 편미분, gradient와 연쇄법칙

[목차](README.md) · [적분](03-integral.md)

<br>

## 입력이 여러 개일 때

L(a,b)=a²+3b²라 하자. a를 바꾸는 동안 b를 고정하면 ∂L/∂a=2a. b를 바꾸는 동안 a를 고정하면 ∂L/∂b=6b다. 편미분은 다른 변수를 고정하고 한 변수의 국소 영향을 측정한다.

~~~math
\nabla L(a,b)=\begin{bmatrix}2a\\6b\end{bmatrix}
~~~

이 함수는 전미분 가능하므로 두 편미분을 묶은 기울기 벡터가 0이 아닐 때 그 방향이 유클리드 거리 기준으로 가장 가파른 상승 방향이다. 원점에서는 두 편미분이 모두 0이다. 어느 쪽으로 움직여도 일차 변화가 0이므로 이때는 이차항을 봐야 한다. 작은 이동 v=(v_a,v_b)에 대한 변화는 ∇Lᵀv로 근사된다. 내적이 가장 음수가 되는 방향은 같은 길이의 이동 중 -∇L 방향이다.

<br>

## 합성된 함수의 변화

y=f(g(x))라 하자. x의 작은 변화 Δx가 g에서 약 g′(x)Δx가 되고, 다시 f에서 약 f′(g(x))g′(x)Δx가 된다. 따라서

~~~math
\frac{dy}{dx}=f'(g(x))g'(x)
~~~

근사식에서 등식으로 넘어가는 근거를 적어 보자. $u=g(x)$라 쓰고 $t\ne0$에서 $D(t)=[f(u+t)-f(u)]/t$, $D(0)=f'(u)$로 정한다. 미분의 정의로 $D$는 0에서 연속이다. 그러면 $t=0$을 포함해 $f(u+t)-f(u)=D(t)t$가 정확하다. $t=g(x+h)-g(x)$를 넣으면

~~~math
\frac{f(g(x+h))-f(g(x))}{h}
=D(t)\frac{g(x+h)-g(x)}h.
~~~

$h$가 0으로 가면 $g$의 연속성으로 $t$도 0으로 가고 두 인수가 각각 $f'(u)$와 $g'(x)$에 접근한다. 안쪽 변화량이 0인 경우에도 $t$로 나누지 않아 논리가 유지된다.

이것이 chain rule(연쇄법칙)이다. 엄밀한 성립에는 해당 점의 미분 가능성이 필요하다.

~~~mermaid
flowchart LR
 X["x"] --> G["g(x)"] --> F["f(g(x))"] --> L["Loss"]
 L -. "local gradient" .-> F
 F -. "multiply local derivative" .-> G
 G -. "multiply local derivative" .-> X
~~~

<br>

## 한 개의 뉴런으로 계산하기

z=wx+b, L=(z-y)²/2. x=2,w=1,b=0,y=5이면 z=2, L=4.5다. dL/dz=z-y=-3, dz/dw=x=2. 연쇄법칙으로 dL/dw=-6이다. 학습률 0.1로 이동하면 w=1-0.1×(-6)=1.6, z=3.2, L=1.62다.

역전파(Backpropagation)는 계산 그래프에서 이러한 국소 미분을 역방향으로 전달하고 여러 경로에서 모인 기여를 합한다. 경사하강법은 역전파로 얻은 gradient를 사용해 파라미터를 이동하는 별개의 과정이다.

[최적화](../optimization/README.md).

<br>

## 여러 경로가 만나면 더한다

L=(a+b)², a=w, b=2w라면 dL/dw=2(a+b)×1+2(a+b)×2=6(a+b)=18w다. 두 경로가 같은 w에 의존하므로 gradient 기여를 합한다. w=1이면 L=9, gradient=18이다. 계산 그래프의 forward 값과 backward 값은 다르며, Jacobian 및 vector-Jacobian product는 [다변수 미분](05-multivariable-taylor.md)에서 연결한다.

<br>

<!-- lesson-nav:start -->
[이전: 미분](01-derivative.md) · [상위 목차](README.md) · [다음: 미분 공식 유도](04-derivative-rules.md)
<!-- lesson-nav:end -->
