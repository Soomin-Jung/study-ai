# 대수학(Algebra) · 식에서 구조를 읽는 법

[수학 목차](../README.md)

문자 계산부터 시작하여 방정식, 함수, 지수, 로그의 정의와 법칙을 차례대로 전개한다. 처음에는 1~8장에서 수의 범위와 역함수를 연결하고 10~12장에서 그래프를 읽는다. 9장의 확률 응용은 [조건부 확률](../06-probability-from-events.md)을 익힌 뒤 다시 읽어도 된다. 실수 지수의 존재와 연속성을 더 엄밀히 확인하려면 [극한과 중간값](../calculus/00-limits-and-continuity.md), 복리와 자연상수의 일치는 [로그의 적분 정의](../calculus/06-exp-log-calculus.md)로 이어진다.

<br>

## 식을 읽다가 막힌 자리에서 시작하기

| 눈에 들어온 식 | 먼저 따져 볼 조건 | 다음에 만나는 곳 |
|---|---|---|
| $(x-r)Q(x)=0$ | [곱이 0일 때와 인수정리](02-polynomials-and-equations.md) | [특성방정식(characteristic equation)](../linear-algebra/03-eigen.md) |
| $Ax=b$ | [소거 후 남은 식이 모순인가](02b-systems.md) | [여러 미지수와 자유변수](../linear-algebra/07-linear-systems.md) |
| $f^{-1}$ | [각 출력에 입력이 하나씩 있는가](03-functions-and-inverses.md) | [역삼각함수](../geometry/04-inverse-trigonometry.md) |
| $\sum_i(y_i-t)^2$ | [어느 항이 0으로 사라지는가](02-polynomials-and-equations.md) | [평균과 분산](../probability-statistics/04-expectation-and-covariance.md) |
| $-\sum_t\ln p_t$ | [각 확률이 양수인가](07-log-laws-and-equations.md) | [음의 로그 우도(NLL, Negative Log-Likelihood)](09-logarithms-in-ai.md) |
| $\sin(\omega t+\phi)$ | [괄호 안에서 같은 입력이 되는 위치](10-function-transformations.md) | [주기와 위상](../geometry/03-amplitude-frequency-phase.md) |

<br>

## 읽는 순서

1. [문자와 식](01-variables-and-expressions.md)
2. [다항식과 방정식](02-polynomials-and-equations.md)
   - [분모와 근호가 있는 식의 해집합](02a-domain-and-sign.md)
   - [연립일차방정식](02b-systems.md)
3. [함수, 정의역, 합성과 역함수](03-functions-and-inverses.md)
4. [거듭제곱과 근호](04-powers-and-roots.md)
5. [지수함수와 성장률](05-exponential-growth.md)
6. [로그의 정의와 그래프](06-logarithms.md)
7. [로그 법칙과 방정식](07-log-laws-and-equations.md)
8. [이진 로그, 상용로그, 자연로그](08-log-bases-and-e.md)
9. [로그의 실제 사용: 확률, AI, 시스템](09-logarithms-in-ai.md)
10. [함수의 변환: 부호, 크기, 이동](10-function-transformations.md)
11. [로그의 다양한 형태와 그래프](11-log-transformations.md)
12. [성장률, 로그 축과 점근적 크기](12-growth-and-inverse-scales.md)

참고: [OpenStax Algebra and Trigonometry 2e](https://openstax.org/details/books/algebra-and-trigonometry-2e). 각 장의 계산은 설명용으로 직접 전개하였다.

<br>

<!-- lesson-nav:start -->
[상위 목차](../README.md) · [다음: 문자와 식](01-variables-and-expressions.md)
<!-- lesson-nav:end -->
