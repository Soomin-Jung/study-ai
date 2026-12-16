# Muon: 행렬 업데이트와 Newton–Schulz 반복

[수학 목차](../README.md) · [SVD](../linear-algebra/05-svd-and-pca.md)

<br>

## 왜 좌표가 아니라 행렬의 방향을 보는가

Muon(MomentUm Orthogonalized by Newton–Schulz)은 2차원 신경망 weight의 momentum update에 행렬 단위의 근사 직교화를 적용하는 optimizer다. Adam의 element-wise scale과 달리 행렬의 singular direction을 활용한다. 원래 gradient G의 compact SVD가 UΣVᵀ라면 이상적 polar 방향 UVᵀ는 0이 아닌 singular values를 1로 맞춘다. 정사각 full-rank가 아니면 UVᵀ는 partial isometry이며 양쪽에서 항상 identity가 되는 것은 아니다.

예를 들어 G=diag(4,0.5)에서 방향은 유지하되 크기를 [1,1]로 맞추는 이상 모델을 생각할 수 있다. 작은 singular direction을 상대적으로 강화하는 직관이지만 task loss의 개선을 보장하지 않는다.

<br>

## Newton–Schulz가 왜 도움이 되는가

SVD를 매 update마다 직접 구하면 비용이 크다. 정규화된 X=G/||G||_F(G≠0)에 단순한 cubic 반복

~~~math
X_{k+1}=\frac32 X_k-\frac12 X_kX_k^TX_k
~~~

을 적용하면 X=UΣVᵀ에서 X Xᵀ X=UΣ³Vᵀ이다. 따라서 각 singular value는 s→1.5s-0.5s³로 바뀐다. 0<s<1에서는 s보다 크고 1보다 작다. 1은 fixed point다. 0은 0으로 남는다. 이것이 반복으로 특잇값을 1 근처로 이동시키는 수학적 직관이다.

![cubic Newton–Schulz의 특잇값 변환](../assets/math-review-newton-schulz.svg)

실제 Muon은 빠른 유한 반복을 위한 별도 계수의 quintic polynomial을 사용하므로 위 cubic 식과 정확히 같지 않다. 원 구현의 계수와 scaling은 실험적으로 선택되었으며 모든 특잇값이 정확히 1로 수렴한다고 주장하지 않는다. 실제 업데이트에 weight decay, momentum/Nesterov, matrix aspect-ratio scaling 및 다른 parameter용 optimizer가 결합될 수 있다.

공식 근거: [Keller Jordan, Muon](https://kellerjordan.github.io/posts/muon/), [PyTorch Muon](https://docs.pytorch.org/docs/main/generated/torch.optim.Muon.html).

<br>

<!-- lesson-nav:start -->
[이전: 경사하강법과 AdamW](01-gradient-and-adam.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
