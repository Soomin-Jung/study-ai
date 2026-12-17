# 정규화의 통계량과 미분

[수학 목차](../README.md)

<br>

## 분산과 평균제곱은 왜 다른가

n개 feature의 평균 μ, 분산 v=Σ(x_i-μ)²/n을 전개하면 v=Σx_i²/n-μ²다. 따라서 RMS²=v+μ²다. LayerNorm은 공통 shift를 제거하는 반면 RMSNorm은 제거하지 않는 이유를 이 식에서 볼 수 있다.

LayerNorm에서 z=(x-μ)/sqrt(v+ε)는 mean=0, variance=v/(v+ε)다. ε가 0이고 v>0일 때만 정확히 variance=1이다. RMSNorm에서 r=sqrt(mean(x²)+ε), z=x/r의 RMS는 sqrt(mean(x²)/(mean(x²)+ε))다. ε>0이면 all-zero 입력도 계산할 수 있지만 norm=1이 되지는 않는다.

<br>

## RMSNorm의 Jacobian을 직접 구한다

r²=Σx_i²/n+ε이므로 ∂r/∂x_j=x_j/(nr)다. z_i=x_i/r에서 몫의 미분을 적용하면

~~~math
\frac{\partial z_i}{\partial x_j}=\frac{\delta_{ij}}r-\frac{x_i x_j}{nr^3}
~~~

이다. δ_ij는 i=j면 1, 아니면 0인 Kronecker delta(크로네커 델타)다. 한 feature의 변화가 r을 통해 다른 feature에도 영향을 준다. 따라서 normalization은 단순한 독립 element-wise activation이 아니다. learned scale γ_i는 해당 Jacobian 행을 곱한다.

<br>

## 평균을 빼면 어떤 변화가 사라지는가

한 토큰의 특징 $n$개를 열벡터 $x$로 쓰고 모든 성분이 1인 열벡터를 $\mathbf 1$이라 하자. 중심화 행렬을 $P=I-\mathbf 1\mathbf 1^T/n$으로 놓는다. $\mathbf 1^Tx$는 성분 합이므로 $c=Px$는 각 성분에서 같은 평균을 뺀 결과다. 이미 중심을 맞춘 벡터에는 다시 적용해도 변화가 없어 $P^2=P$다. 또한 $P^T=P$다.

학습 계수와 편향을 적용하기 전 층 정규화는 $s=\sqrt{c^Tc/n+\epsilon}$, $z=c/s$다. 여기서는 $\epsilon>0$이다. 입력을 $h$만큼 움직일 때 중심화 결과는 $Ph$만큼 변한다. 제곱합의 일차 변화는 $2c^TPh=2c^Th$다. 따라서 $s$의 일차 변화는 $c^Th/(ns)$이고 몫의 미분으로

~~~math
J_{\mathrm{LN}}h=\frac{Ph}{s}-\frac{c(c^Th)}{ns^3},
\qquad J_{\mathrm{LN}}=\frac Ps-\frac{cc^T}{ns^3}.
~~~

세 방향을 각각 넣어 보면 두 항이 하는 일을 구별할 수 있다.

- 공통 이동 $h=\mathbf 1$에서는 $P\mathbf 1=0$이고 $c^T\mathbf 1=0$이다. 따라서 $\epsilon$이 양수여도 변화가 정확히 0이다.
- 중심화한 벡터 $c\ne0$를 늘리는 방향에서는 $J_{\mathrm{LN}}c=(s^2-c^Tc/n)c/s^3=\epsilon c/s^3$이다. 크기 변화가 얼마나 남는지는 $\epsilon$에 달려 있다.
- 평균이 0이고 $c$와 직교하는 $h$에서는 $Ph=h$이고 두 번째 항이 사라져 $h/s$가 남는다.

위의 RMSNorm 식은 이 계산에서 $P$를 $I$로, $c$를 $x$로 바꾸면 얻는다. 특히 상수 입력 $x=a\mathbf 1$에 공통 이동을 주면 RMSNorm에서는 $\epsilon\mathbf 1/(a^2+\epsilon)^{3/2}$가 남는다. 반면 층 정규화는 모든 상수 입력을 0으로 보낸다. 마지막에 성분별 학습 계수를 곱하면 각 출력 행의 배율도 그만큼 달라진다.

<br>

## 안정적으로 분산을 구하는 이유

평균과 분산을 한 번에 누적하려면 이전 $n$개의 평균을 $m$, 편차 제곱합을 $S$라 쓰자. 새 값 $x$가 들어왔을 때 $\delta=x-m$, 새 평균은 $m'=m+\delta/(n+1)$이다. 이전 표본을 새 평균 기준으로 다시 쓰면

~~~math
\sum_{i=1}^n(x_i-m')^2=S+n(m-m')^2
~~~

이다. 교차항은 $\sum_i(x_i-m)=0$이라 사라졌다. 새 표본의 편차 $x-m'=n\delta/(n+1)$를 제곱해 더하면

~~~math
S'=S+\frac{n+n^2}{(n+1)^2}\delta^2=S+\delta(x-m').
~~~

첫 값은 평균으로 두고 $S=0$으로 시작한다. 마지막에 개수로 나누면 층의 분산이다. 이 전개는 큰 두 제곱의 차를 직접 계산하지 않는 웰포드 갱신의 근거다. 입력을 저장할 때 이미 사라진 편차까지 되살릴 수는 없다.

v=mean(x²)-mean(x)²는 정확한 수학식이지만 큰 공통 평균에 작은 편차가 있으면 가까운 두 큰 값의 차에서 오차가 커질 수 있다. 두 pass로 중심화한 뒤 제곱을 합하거나 Welford 계열 누적을 사용하면 이런 상쇄 문제를 줄일 수 있다. 실제 GPU kernel은 dtype, reduction 순서 및 parallel merge를 고려한다.

L2 normalization x/||x||는 0벡터에서 정의되지 않는다. epsilon 또는 clamp를 사용한 구현은 순수 수학식과 다르다. [수치 정밀도](../engineering-math/04-numerical-precision.md).

<br>

<!-- lesson-nav:start -->
[상위 목차](README.md)
<!-- lesson-nav:end -->
