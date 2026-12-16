# 로그 법칙: 왜 곱셈이 덧셈으로 바뀌는가

<br>

## 곱의 로그

u=log_b A, v=log_b B라고 놓으면 A=b^u, B=b^v다. 두 수를 곱하면 AB=b^u b^v=b^(u+v)다. 이 식의 지수를 다시 로그로 구하면 다음 법칙이 나온다.

~~~math
\log_b(AB)=\log_b A+\log_b B
~~~

예: log₂(8×4)=log₂32=5이고, log₂8+log₂4=3+2=5다. A와 B가 양수이며 b>0, b≠1이어야 한다.

<br>

## 나눗셈과 거듭제곱

A/B=b^u/b^v=b^(u-v)이므로 log_b(A/B)=log_b A-log_b B다. A^r=(b^u)^r=b^(ur)이므로 log_b(A^r)=r log_b A다. r은 실수이고 A>0이다.

| 원래 식 | 변환 | 수치 예 |
|---|---|---|
| log_b(AB) | log_b A+log_b B | log₂(8×4)=3+2 |
| log_b(A/B) | log_b A-log_b B | log₂(8/4)=3-2 |
| log_b(A^r) | r log_b A | log₂(8²)=2×3 |
| log_b(1/A) | -log_b A | log₂(1/8)=-3 |
| log_b√A | (1/2) log_b A | log₂√16=2 |

log_b(A+B)는 일반적으로 log_b A+log_b B가 아니다. 예: A=2, B=4이면 log₂(2+4)=log₂6≈2.585이지만 log₂2+log₂4=1+2=3이다. 따라서 합에는 곱의 로그 법칙을 적용할 수 없다.

<br>

## 밑 변환 공식

y=log_b x에서 b^y=x다. 양변에 자연로그 ln을 취하면 y ln b=ln x이므로

~~~math
\log_b x=\frac{\ln x}{\ln b}
~~~

이다. 자연로그 대신 같은 유효한 밑 c를 사용해 log_c x/log_c b로 써도 된다. 예: log₂10≈2.302585/0.693147≈3.321928. 계산기가 ln만 제공해도 어떤 유효한 밑의 로그를 구할 수 있다.

<br>

## 지수방정식과 로그방정식

3×2^x=24 → 2^x=8 → x=log₂8=3이다. 1.2^x=2라면 x=ln2/ln1.2≈3.8018이다. 반대로 log₂(x-1)=3이면 x-1=8, x=9다. 처음의 정의역 x>1을 만족한다.

log₂x+log₂(x-2)=3은 x>2가 필요하다. 합치면 log₂[x(x-2)]=3, x²-2x=8이다. (x-4)(x+2)=0이므로 후보 4,-2 중 정의역을 만족하는 4만 해다. 로그식을 정리할 때 진수의 양수 조건을 잊으면 가짜 해가 생긴다.

<br>

## 로그 부등식

log₂x>3이면 x>8이다. 밑이 1/2라면 log_(1/2)x>3에서 x<1/8이며 양수 조건까지 포함해 0<x<1/8이다. 밑이 1보다 큰지 작은지가 부등호 방향을 결정한다.

<br>

<!-- lesson-nav:start -->
[이전: 로그의 정의와 그래프](06-logarithms.md) · [상위 목차](README.md) · [다음: 이진 로그, 상용로그, 자연로그](08-log-bases-and-e.md)
<!-- lesson-nav:end -->
