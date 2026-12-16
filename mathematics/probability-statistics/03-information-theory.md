# 정보이론: 정보량, 엔트로피, KL과 TV

[수학 목차](../README.md)

<br>

## 희귀한 사건이 더 많은 정보를 준다는 뜻

정보량 I(p)는 확률 p가 작을수록 증가하고, 독립 사건에서 더해지기를 원한다. I(pq)=I(p)+I(q), 연속성 및 단조성을 가정하면 I(p)=-k ln p(k>0) 꼴이다. 밑 2는 bit, 자연로그는 nat다. p=1이면 0, p=1/2이면 1 bit다. 이를 전자 신호의 실제 bit 수와 혼동하지 않는다.

Entropy(엔트로피)는 정보량의 기대값이다.

~~~math
H(p)=-\sum_i p_i\ln p_i
~~~

p=0인 항은 극한 p ln p→0으로 처리한다. 두 후보가 균등하면 ln2 nat, 확정된 하나만 있으면 0이다. N개 유한 후보에서 H≤ln N이며 균등분포가 최대다. 아래 KL 비음수성에 균등분포 q=1/N을 대입하면 이 결과가 나온다.

![이진 엔트로피](../assets/math-review-entropy.svg)

<br>

## Cross entropy와 KL은 무엇이 다른가

실제 분포 p와 모델 q에서 H(p,q)=-Σp_i ln q_i다. 실제 결과의 모델 정보량 평균이다. Kullback–Leibler Divergence(쿨백–라이블러 발산, KL)는

~~~math
D_{\rm KL}(p\|q)=\sum_i p_i\ln(p_i/q_i)=H(p,q)-H(p)
~~~

이다. ln u≤u-1에 u=q_i/p_i를 대입하면 p_i ln(p_i/q_i)≥p_i-q_i다. p_i>0인 항들을 더하면 우변은 1-Σ_{p_i>0}q_i≥0이다. q가 0인 곳에 p가 양수면 KL은 무한대다. 두 분포가 같을 때 KL=0이고 일반적으로 방향에 따라 값이 다르다. 고정된 target p에서 cross entropy 최소화와 KL 최소화가 같은 이유다.

<br>

## Total Variation과 SD

Total Variation Distance(총변동거리, TV)는 유한 분포에서 1/2 Σ|p_i-q_i|다. min(p_i,q_i)=(p_i+q_i-|p_i-q_i|)/2를 더하면 Σ min(p,q)=1-TV다. 표준 speculative sampling에서 draft 수락 규칙 min(1,p_i/q_i)의 기대값이 바로 이 겹침 질량이다. 따라서 TV는 SD의 기대 수락률과 직접 연결된다. KL과 TV는 서로 같은 양이 아니다.

[정확한 speculative sampling](../../inference/speculative-decoding/03-exact-sampling.md). [Shannon, A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x).

<br>

<!-- lesson-nav:start -->
[이전: 우도, 표본화와 추정](05-likelihood-and-sampling.md) · [상위 목차](README.md) · [다음: 분포의 모양과 매개변수](06-distribution-parameters.md)
<!-- lesson-nav:end -->
