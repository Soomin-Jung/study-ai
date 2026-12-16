# 미분 공식은 어떻게 유도되는가

[수학 목차](../README.md)

<br>

## 거듭제곱, 합, 곱

양의 정수 n에서 (x+h)^n을 전개하면 x^n+nx^(n-1)h+나머지 h² 이상의 항이다. 차를 h로 나누고 h→0을 취하면 (x^n)'=nx^(n-1)이다. n=0은 상수의 미분 0으로 별도 확인한다. 실수 지수로 확장할 때 일반적으로 x>0이라는 정의역을 확인한다.

극한의 선형성으로 (af+bg)'=af'+bg'를 얻는다. 곱의 변화는 f(x+h)g(x+h)-f(x)g(x)이며, 중간에 f(x+h)g(x)를 더하고 빼면

~~~math
(fg)'=f'g+fg'
~~~

이다. 두 함수가 모두 변하므로 두 항이 생긴다. 나눗셈은 g≠0에서 역수와 곱의 법칙으로 (f/g)'=(f'g-fg')/g²를 얻는다.

<br>

## 지수와 로그

자연지수 e^x는 도함수가 자신인 함수로 정의할 수 있다. 역함수 y=ln x에 대해 e^y=x를 미분하면 e^y y'=1, 따라서 y'=1/x(x>0)다. 밑 b의 지수는 b^x=e^(x ln b)이므로 연쇄법칙에서 (b^x)'=b^x ln b다.

~~~math
(\sin x)'=\cos x,\qquad(\cos x)'=-\sin x
~~~

각도 x를 라디안으로 두고 sin(x+h)=sin x cos h+cos x sin h에 대입한다. h→0에서 sin h/h→1, (cos h-1)/h→0이므로 첫 식이 나온다. 이 극한은 단위원의 기하학으로 정당화할 수 있다.

<br>

## 활성화 함수의 미분

σ(x)=(1+e^(-x))^(-1)에 역수와 연쇄법칙을 적용하면 σ'=e^(-x)/(1+e^(-x))²=σ(1-σ)다. SiLU=xσ(x)는 곱의 법칙으로 σ+xσ'가 된다. GELU=xΦ(x)는 Φ가 정규밀도의 적분이므로 Φ'=φ이고, GELU'=Φ+xφ다. [활성화 함수](../activations/README.md).

<br>

## 미분 불가능한 점

|x|에서 x=0의 오른쪽 차분은 1, 왼쪽은 -1이다. 두 극한이 달라 도함수가 없다. ReLU도 마찬가지다. 자동미분 라이브러리는 특정 값을 선택할 수 있지만 그것이 고전적 도함수가 새로 존재한다는 뜻은 아니다.

참고: [OpenStax Calculus](https://openstax.org/details/books/calculus-volume-1).

<br>

<!-- lesson-nav:start -->
[이전: 적분](03-integral.md) · [상위 목차](README.md) · [다음: 다변수 미분과 Taylor](05-multivariable-taylor.md)
<!-- lesson-nav:end -->
