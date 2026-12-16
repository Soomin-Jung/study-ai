# 논문에서 만나는 로그 확률과 손실

**언어 모델(LM, Language Model)**이 다음 **토큰(token, 처리 단위)**을 예측할 때 정답에 0.8이라는 **확률(probability)**을 주었다고 하자. 같은 예측에서 $-0.223$, $0.223$, $1.386$이 모두 나올 수 있다. 각각 무엇을 로그(logarithm) 안에 넣었는지 확인해야 한다. 이 장의 $\ln$은 [자연로그(natural logarithm)](08-log-bases-and-e.md)다.

<br>

## 긴 문장의 확률을 곱에서 합으로 바꾼다

**조건부 확률(conditional probability)**의 정의 $P(B\mid A)=P(A\cap B)/P(A)$에서 $P(A)>0$이라 하자. $P$는 확률, $\cap$은 두 사건이 함께 일어남, 세로줄 오른쪽은 이미 주어진 조건이다. 양변에 $P(A)$를 곱하면 $P(A\cap B)=P(A)P(B\mid A)$다. 긴 사건을 앞부분과 마지막 하나로 계속 나누면 [확률의 연쇄법칙(chain rule of probability)](../06-probability-from-events.md)이 된다.

~~~math
\begin{aligned}
P_\theta(x_{1:T})&=\prod_{t=1}^T P_\theta(x_t\mid x_{<t}),\\
\ln P_\theta(x_{1:T})&=\sum_{t=1}^T\ln P_\theta(x_t\mid x_{<t}).
\end{aligned}
~~~

$\theta$는 모델의 매개변수(parameter), $T$는 길이, $x_{1:T}$는 첫 토큰부터 마지막까지다. $x_{<t}$는 $t$ 직전까지의 기록이므로 첫 단계에서는 비어 있다. $\prod$는 각 항을 곱하고 $\sum$은 더한다. 둘째 줄은 모든 인자가 양수일 때 [곱의 로그](07-log-laws-and-equations.md)를 반복한 결과다.

공정한 동전을 독립적으로 세 번 던지면 앞면만 나올 확률은 $1/8$이다. 문장의 세 조건부 확률이 $1/2,1/4,1$이어도 곱은 $1/8$이다. 후자에는 **독립성(independence)**이 필요 없다. 두 경우 모두 밑 2의 로그는 $-3$이지만 각 위치의 기여는 $(-1,-1,-1)$과 $(-1,-2,0)$으로 다르다.

0.1을 천 번 곱한 $10^{-1000}$은 통상적인 64비트 부동소수점(floating point)에서 0으로 반올림된다. 이것이 **언더플로(underflow, 수치 범위 미달)**의 한 결과다. 각 단계에서 먼저 계산한 로그를 더하면 $1000\ln0.1\approx-2302.585$다. 이미 0이 된 곱에 로그를 취하면 원래 값을 복원할 수 없다.

<br>

## 같은 식에서 무엇을 고정하는가

모델을 고정하고 결과를 바꾸면 확률을 읽는다. 반대로 관측한 문장을 고정하고 $\theta$를 바꾸며 그 문장에 부여한 확률을 비교할 때 이를 **우도(likelihood)**라 한다. 매개변수들에 대해 합이 1일 필요는 없다. 자연로그는 순서를 유지하고 음수 부호는 순서를 뒤집는다. 따라서 양의 우도를 최대로 하는 매개변수는 다음 **음의 로그 우도(NLL, Negative Log-Likelihood)**를 최소로 한다.

~~~math
L(\theta)=-\ln P_\theta(x_{1:T})
=\sum_{t=1}^{T}\underbrace{-\ln P_\theta(x_t\mid x_{<t})}_{\text{one token}}.
~~~

![정답 확률 p와 토큰 하나의 음의 로그 우도](../assets/negative-log.svg)

가로축은 정답 확률 $p$, 세로축은 **손실(loss)** $-\ln p$이고 단위는 내트(nat, natural unit of information)다. $p=1$이면 0, $0.8$이면 약 0.223, $0.1$이면 약 2.303, $0.01$이면 약 4.605다. $p$를 열 배 줄일 때마다 $\ln10$이 더해진다. $p=0$에 실수 로그값은 없다. 양수 쪽에서 접근하는 극한으로 손실을 $+\infty$까지 확장한다.

[교차 엔트로피(CE, Cross-Entropy)](../07-softmax-cross-entropy.md) $-\sum_i q_i\ln p_i$에서 $q_i$는 목표 확률, $p_i$는 예측 확률이다. 정답 $k$에만 1을 놓는 **원핫 표현(one-hot encoding)**이면 $-\ln p_k$만 남는다. 목표가 $(0.75,0.25)$라면 두 항의 가중합이므로 첫 항만 취할 수 없다. 목표가 0인 항은 합에서 제외한다.

문장별 합과 토큰별 평균도 구분한다. 길이 1과 3인 문장의 손실 합이 각각 2와 3이면 모든 토큰의 평균은 $5/4$지만 문장별 평균을 다시 평균하면 $(2+1)/2=1.5$다. 분모를 달리하면 짧은 문장의 비중이 달라진다. [우도 추정](../probability-statistics/05-likelihood-and-sampling.md)에서 이런 목적함수(objective function)를 매개변수의 함수로 다룬다.

<br>

## 로그 확률, 로짓, 정규화 전 점수

두 결과 중 하나를 고르는 **이진 분류(binary classification)**에서 $0<p<1$이라 하자. **로그 확률(log probability)**은 $\ln p$다. 성공 확률을 실패 확률로 나눈 **오즈(odds, 승산)**와 그 로그인 **로짓(logit, 로그 승산)**은 다음과 같다.

~~~math
o=\frac{p}{1-p},\qquad z=\ln o,\qquad
e^z(1-p)=p\iff p=\frac{e^z}{1+e^z}=\frac1{1+e^{-z}}.
~~~

마지막 식이 [로지스틱 시그모이드(logistic sigmoid)](../activations/sigmoid.md)다. $p=0.8$에서 $\ln p\approx-0.223$, $-\ln p\approx0.223$, $z=\ln4\approx1.386$이다. 성공과 실패를 바꾸면 오즈가 역수가 되어 로짓 부호가 바뀐다. $p=0.5$에서는 로짓이 0이지만 손실은 $\ln2$다.

여러 범주의 점수 $z_1,\ldots,z_K$를 흔히 로짓들(logits)이라고 부른다. **소프트맥스(softmax, 정규화 지수 함수)** $p_i=e^{z_i}/\sum_j e^{z_j}$에서 분모는 공통이므로 $p_i/p_j=e^{z_i-z_j}$다. 따라서 $z_i-z_j=\ln(p_i/p_j)$다. 두 범주일 때 바로 이 **차이**가 이진 로짓이다. 모든 점수에 같은 수를 더해도 차이와 확률은 그대로다.

<br>

## 큰 점수를 지수로 만들기 전에 공통 크기를 뺀다

유한한 실수 점수가 $K\ge1$개라면 $m=\max_j z_j$를 최댓값으로 잡는다. **로그 지수합(LSE, Log-Sum-Exp)**에서 $e^m$을 묶는다.

~~~math
\begin{aligned}
\operatorname{LSE}(z)&=\ln\sum_j e^{z_j}
=\ln\left(e^m\sum_j e^{z_j-m}\right)
=m+\ln S,\\
S&=\sum_j e^{z_j-m},\qquad
1\le S\le K,\\
-\ln p_k&=(m-z_k)+\ln S.
\end{aligned}
~~~

모든 지수가 0 이하이고 최댓값 자리는 $e^0=1$이다. 그래서 합은 1 이상 $K$ 이하다. $m\le\operatorname{LSE}(z)\le m+\ln K$이며 모든 점수가 같으면 위쪽 경계에 닿는다.

$z=(1000,1001)$이면 $e^{1001}$을 직접 만들 때 64비트 부동소수점에서 **오버플로(overflow, 수치 범위 초과)**가 난다. 옮긴 점수는 $(-1,0)$이고 $\ln S=\ln(1+e^{-1})\approx0.313262$다. 첫 항이 정답이면 손실은 1.313262, 둘째면 0.313262다. 둘의 차이가 점수 차이 1과 일치한다.

$z=(10^{20},10^{20})$이면 $m+\ln2$를 먼저 저장할 때 작은 부분이 반올림으로 사라질 수 있다. 마지막 줄처럼 $m-z_k$를 먼저 계산하면 $\ln2$가 남는다. 모든 점수가 $-\infty$라면 뺄셈 자체가 정의되지 않는다. [수치 정밀도(numerical precision)](../engineering-math/04-numerical-precision.md)와 [소프트맥스의 미분](../07-softmax-cross-entropy.md)에서 이 경계를 계속 다룬다.

같은 로그가 [이진 탐색(binary search)과 로그 축(logarithmic scale)](12-growth-and-inverse-scales.md)에서는 배율을 몇 번 적용했는지를 센다. 확률에서도 $-\log_2 p=\log_2(1/p)$는 확률이 1에서 몇 번의 반감에 해당하는지 나타낸다.

<br>

<!-- lesson-nav:start -->
[이전: 이진 로그, 상용로그, 자연로그](08-log-bases-and-e.md) · [상위 목차](README.md) · [다음: 함수의 변환](10-function-transformations.md)
<!-- lesson-nav:end -->
