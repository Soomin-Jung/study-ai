# 다변수 미분, Jacobian, Hessian과 Taylor 근사

[수학 목차](../README.md)

<br>

## 벡터 입력과 벡터 출력

입력이 여럿이면 각 축에서 따로 미분할 수 있다는 사실만으로 모든 방향의 변화를 예측할 수 없다. 열벡터 $x$를 $n$차원 입력, $f(x)$를 $m$차원 출력이라 하자. **전미분 가능**하다는 말은 한 개의 $m\times n$ 행렬 $J$로 모든 작은 이동 $h$에 대해

~~~math
f(x+h)=f(x)+Jh+r(h),\qquad
\lim_{h\to0}\frac{\|r(h)\|_2}{\|h\|_2}=0
~~~

이 성립한다는 뜻이다. 세로 이중선은 [벡터의 길이](../linear-algebra/01-tensor-and-matrix.md)다. 한 축으로만 이동하면 $J$의 해당 열이 그 축의 편미분으로 결정된다. 반대로 원점에서 0, 그 밖에서 $xy/(x^2+y^2)$인 함수는 두 축 위에서 항상 0이므로 원점 편미분이 둘 다 0이다. 하지만 $x=y\ne0$으로 접근하면 항상 1/2이어서 연속조차 아니다. 근방에서 모든 편미분이 연속이면 전미분 가능하다. 각 좌표를 하나씩 바꾸고 [평균값 정리](01-derivative.md)를 적용하면 각 변화량은 중간점의 편미분과 해당 이동량의 곱이며, 그 편미분이 원래 점의 값으로 수렴하기 때문이다.

f(x,y)=(x²+y,xy)의 출력 두 개를 각각 두 입력으로 미분하면 Jacobian(야코비 행렬) J가 된다. 행은 출력, 열은 입력이다.

~~~math
J=\begin{bmatrix}2x&1\\y&x\end{bmatrix}
~~~

(2,3)에서 J=[[4,1],[3,2]]. 작은 변화 (0.01,-0.02)는 출력 변화 Jδ=(0.02,-0.01)로 근사한다. 실제 첫 변화는 0.0201, 둘째는 -0.0102다. 버린 이차 항이 차이를 만든다.

합성 g(f(x))의 Jacobian은 J_g J_f다. scalar loss를 역방향으로 전달할 때는 column gradient 관례에서 J_fᵀ∇_f L을 계산한다. 전체 Jacobian을 명시적으로 만들 필요 없이 vector-Jacobian product를 계산할 수 있는 이유다.

<br>

## Taylor 근사는 왜 곡률을 포함하는가

일차 미분은 접선의 기울기다. 기울기 자체의 변화까지 반영하면 이차 근사가 된다. 충분히 매끄러운 함수에서

~~~math
L(w+\delta)\approx L(w)+\nabla L(w)^T\delta+\frac12\delta^TH(w)\delta
~~~

헤세 행렬(Hessian)의 성분은 $H_{ij}=\partial^2 L/(\partial w_i\partial w_j)$다. 두 번 연속 미분 가능하다고 하고 선분 위에서 $g(t)=L(w+t\delta)$라 놓자. 연쇄법칙을 두 번 쓰면 $g'(0)=\nabla L(w)^T\delta$, $g''(t)=\delta^TH(w+t\delta)\delta$다. [한 변수 테일러의 적분 나머지](07-series-and-integration.md)를 $t=1$에서 쓰면

~~~math
g(1)-g(0)-g'(0)=\int_0^1(1-t)\delta^TH(w+t\delta)\delta\,dt.
~~~

선분 전체에서 $H$를 출발점 값으로 고정하면 $\int_0^1(1-t)\,dt=1/2$가 남는다. 실제로 버린 항은 적분 안의 행렬을 $H(w+t\delta)-H(w)$로 바꾼 값이다. 연속성 때문에 이 차이는 이동이 짧아질수록 선분 전체에서 작아진다. 양쪽에 $\delta$가 한 번씩 더 곱해지므로 오차를 $\|\delta\|^2$으로 나눈 값도 0으로 간다. L(a,b)=a²+3b²에서는 H=diag(2,6)이며 이차 근사가 정확하다.

![곡률이 다른 방향의 손실 등고선](../assets/math-review-contour.svg)

등고선에서 같은 손실을 갖는 점들이 타원에 놓인다. 원점에서 같은 거리만큼 각 축을 따라가면 b축의 손실 증가가 a축의 세 배다. 원점 밖에서는 일차 항도 있으므로 곡률만으로 변화량을 비교할 수 없다.

<br>

## 최솟값과 정지점

한 점에서 ∇L=0은 내부의 미분 가능한 국소 최솟값에 필요한 조건이지 충분조건은 아니다. H가 양의 정부호(모든 0이 아닌 v에 vᵀHv>0)이면 충분히 매끄러운 정지점에서 엄격한 국소 최솟값이다. 이차 도함수가 연속이고 정지점의 H에 양·음 고유값이 함께 있으면 두 고유방향에서 이차 항의 부호가 달라 안장점이다. 고유값 0이 있으면 이차 항만으로 결정되지 않을 수 있다. 전역 최적성은 convexity(볼록성) 등의 추가 조건이 필요하다.

참고: [Mathematics for Machine Learning, Vector Calculus](https://mml-book.github.io/) · [최적화](../optimization/README.md).

<br>

<!-- lesson-nav:start -->
[이전: 적분 계산과 급수](07-series-and-integration.md) · [상위 목차](README.md) · [다음: 함수의 모양과 도함수 읽기](08-derivative-graph-atlas.md)
<!-- lesson-nav:end -->
