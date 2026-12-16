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
