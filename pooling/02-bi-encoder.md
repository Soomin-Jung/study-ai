# 02. Bi-encoder, similarity와 contrastive learning

[목차](README.md) · [벡터·내적](../mathematics/03-linear-algebra.md) · [지수와 로그](../mathematics/00-functions-exponents-logarithms.md)

문서 N개를 쿼리와 함께 모델에 입력하면 매 검색마다 N회 모델 평가가 필요하다. Bi-encoder는 q=f(Q), d=g(D)로 독립 인코딩하고 점수 s(q,d)를 저렴한 벡터 연산으로 계산한다. 두 encoder가 파라미터를 공유하는 Siamese 구조일 수도, 비대칭 구조일 수도 있다. 문서 벡터는 미리 계산할 수 있다.

~~~math
s_{\mathrm{dot}}(q,d)=q^Td,\qquad
s_{\mathrm{cos}}(q,d)=\frac{q^Td}{\|q\|_2\|d\|_2}
~~~

내적은 방향과 크기를 반영한다. cosine은 크기를 제거한다. 단위 벡터라면 ||q-d||²=2-2qᵀd이므로 cosine 최대화와 Euclidean 거리 최소화의 순위는 동일하다. 정규화하지 않으면 일반적으로 동치가 아니다.

<br>

## 학습 목표는 왜 contrastive loss인가

정답 문서와 쿼리의 표현은 가까워지고 오답은 멀어져야 한다. positive만 가까이 하면 모든 입력이 같은 벡터로 수렴하는 해가 가능하다. negative를 함께 비교하면 이 퇴행을 억제한다.

batch B개의 정답 쌍 (q_i,d_i)를 만들고 모든 쌍의 점수 S_ij=q_iᵀd_j/τ를 계산한다. 각 쿼리의 정답 문서가 i라면 row-wise cross entropy:

~~~math
L_i=-\ln\frac{\exp(S_{ii})}{\sum_j\exp(S_{ij})},\quad
\frac{\partial L_i}{\partial S_{ij}}=p_{ij}-\mathbf{1}[i=j]
~~~

유도: L_i=-S_ii+log(sum(exp(S_ij))). 첫 항의 미분은 정답 위치만 -1, 둘째는 softmax다. gradient descent는 정답 점수를 높이고 비정답 점수를 낮추는 방향으로 작동한다. temperature τ>0는 차이의 증폭을 조절한다.

예: logits=[2,1,0]이고 정답이 첫째라면 p≈[0.665,0.245,0.090], gradient≈[-0.335,0.245,0.090]. 모든 오답을 같은 강도로 밀어내지 않고 현재 점수가 높은 오답에 더 큰 gradient가 걸린다.

Triplet loss max(0,m+s(q,d-)-s(q,d+))는 margin 위반에만 벌점을 준다. hard negative는 의미가 비슷하지만 정답이 아닌 문서로 훈련 신호를 강화한다. 실제 정답을 negative로 잘못 사용하면 false negative가 된다. 대규모 배치가 무조건 좋은 것은 아니다.

원전: [SBERT (2019)](https://arxiv.org/abs/1908.10084), [DPR (2020)](https://arxiv.org/abs/2004.04906). [Cross-encoder](03-cross-and-late-interaction.md)와 비교한다.
