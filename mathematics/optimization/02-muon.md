# Muon: 행렬 업데이트와 Newton–Schulz 반복

[수학 목차](../README.md) · [SVD](../linear-algebra/05-svd-and-pca.md)

<br>

## 왜 좌표가 아니라 행렬의 방향을 보는가

Muon(MomentUm Orthogonalized by Newton–Schulz)은 2차원 신경망 weight의 momentum update에 행렬 단위의 근사 직교화를 적용하는 optimizer다. Adam의 element-wise scale과 달리 행렬의 singular direction을 활용한다. 직교화에 넣을 행렬 G(예를 들어 모멘텀을 반영한 갱신량)의 compact SVD가 UΣVᵀ라면 이상적 polar 방향 UVᵀ는 0이 아닌 singular values를 1로 맞춘다. 정사각 full-rank가 아니면 UVᵀ는 partial isometry이며 양쪽에서 항상 identity가 되는 것은 아니다.

예를 들어 G=diag(4,0.5)에서 방향은 유지하되 크기를 [1,1]로 맞추는 이상 모델을 생각할 수 있다. 작은 singular direction을 상대적으로 강화하는 직관이지만 task loss의 개선을 보장하지 않는다.

<br>

## Newton–Schulz가 왜 도움이 되는가

SVD를 매 update마다 직접 구하면 비용이 크다. 정규화된 X=G/||G||_F(G≠0)에 단순한 cubic 반복

~~~math
X_{k+1}=\frac32 X_k-\frac12 X_kX_k^TX_k
~~~

을 적용하면 X=UΣVᵀ에서 X Xᵀ X=UΣ³Vᵀ이다. 따라서 각 singular value는 s→1.5s-0.5s³로 바뀐다. 0<s<1에서는 s보다 크고 1보다 작다. 1은 fixed point다. 0은 0으로 남는다. 이것이 반복으로 특잇값을 1 근처로 이동시키는 수학적 직관이다.

증가한다는 사실만으로 어디까지 가는지는 정해지지 않는다. $f(s)=(3s-s^3)/2$로 놓고 두 차이를 인수분해하면

~~~math
f(s)-s=\tfrac12s(1-s)(1+s),\qquad
1-f(s)=\tfrac12(1-s)^2(s+2).
~~~

$0<s<1$에서는 둘 다 양수다. 따라서 수열은 증가하며 1로 위가 막힌다. 실수의 완비성으로 극한이 존재하고 다항식이 연속이므로 극한은 $f(s)=s$인 점이다. 양의 초깃값보다 작아질 수 없어 0은 배제되고 1만 남는다. 두 번째 식은 1에 가까워질 때 오차가 제곱에 비례해 작아짐도 보여 준다. 그림에서 실선과 항등선 사이의 세로 간격이 첫 번째 차이다.

![cubic Newton–Schulz의 특잇값 변환](../assets/math-review-newton-schulz.svg)

[PyTorch Muon의 공개 인자](https://docs.pytorch.org/docs/main/generated/torch.optim.Muon.html)에 제시된 계수 $(3.4445,-4.775,2.0315)$를 쓰는 5차식은 $g(s)=3.4445s-4.775s^3+2.0315s^5$다. 직접 1을 대입하면 $g(1)=0.701$이다. 앞의 3차 반복과 달리 1이 고정점조차 아니므로 앞에서 증명한 단조수렴을 이 식에 적용할 수 없다. 위 그림은 3차식만 나타낸다. 실제 배포에서는 설치한 버전의 계수와 반복 횟수를 확인해야 한다. 원 구현의 계수와 scaling은 실험적으로 선택되었으며 모든 특잇값이 정확히 1로 수렴한다고 주장하지 않는다. 실제 업데이트에 weight decay, momentum/Nesterov, matrix aspect-ratio scaling 및 다른 parameter용 optimizer가 결합될 수 있다.

공식 근거: [Keller Jordan, Muon](https://kellerjordan.github.io/posts/muon/), [PyTorch Muon](https://docs.pytorch.org/docs/main/generated/torch.optim.Muon.html).

<br>

<!-- lesson-nav:start -->
[이전: 경사하강법과 AdamW](01-gradient-and-adam.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
