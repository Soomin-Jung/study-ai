# 변화량에서 미분까지

[목차](README.md) · [함수와 그래프](../00-math-primer/04-functions-and-graphs.md)

<br>

## 왜 순간 변화율을 알아야 하는가

함수 f(x)=x²에서 입력 2를 3으로 바꾸면 출력이 4에서 9로 변한다. 평균 변화율은 (9-4)/(3-2)=5다. 그러나 x=2에서 아주 조금 움직이는 경우에도 변화율이 5일까? 2에서 2.1로 옮기면 (4.41-4)/0.1=4.1이다. 변화 폭에 따라 평균 변화율이 달라진다.

![제곱 함수와 접선](../assets/derivative-tangent.svg)

<br>

## 극한을 쓰는 이유

x를 h만큼 움직였을 때 평균 변화율을 계산한다.

~~~math
\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h,\quad h\ne0
~~~

h를 0에 가깝게 만들면 2x+h는 2x에 가까워진다. 처음부터 0으로 나눈 것이 아니다. 이것이 도함수다.

~~~math
f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}h=2x
~~~

x=2에서 f′(2)=4. 입력을 0.01만큼 늘리면 출력 변화는 약 4×0.01=0.04다. 실제 변화 2.01²-4=0.0401과 차이는 0.0001이다. 이 차이는 이차 항에서 생긴다.

<br>

## 선형 근사와 AI

~~~math
f(x+h)\approx f(x)+f'(x)h
~~~

미분은 작은 변화에 대한 일차 근사를 제공한다. 손실 함수의 미분 부호가 양수라면 작은 음의 변화가 손실을 줄일 수 있다. 이 성질이 경사하강법의 출발점이다. 미분값이 0이라는 사실은 최소점이라는 충분조건이 아니다. 최대점이나 평평한 지점일 수도 있다.

참고: [Dive into Deep Learning: Calculus](https://en-v2.d2l.ai/chapter_preliminaries/calculus.html). [연쇄법칙](02-chain-rule.md).

<br>

## 미분의 단위와 연속성

f가 거리(m), x가 시간(s)이면 f′의 단위는 m/s다. 입력과 출력의 단위가 바뀌면 기울기의 숫자도 바뀐다. 미분 가능하면 해당 점에서 연속이지만 연속이라고 항상 미분 가능한 것은 아니다. |x|의 원점은 반례다. [미분 공식 유도](04-derivative-rules.md).

<br>

<!-- lesson-nav:start -->
[이전: 극한과 연속](00-limits-and-continuity.md) · [상위 목차](README.md) · [다음: 미분 공식 유도](04-derivative-rules.md)
<!-- lesson-nav:end -->
