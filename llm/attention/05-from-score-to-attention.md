# Attention의 수학: 점수에서 정보의 가중합까지

[Attention 목차](README.md) · [행렬과 텐서](../../mathematics/linear-algebra/README.md) · [Softmax의 유도](../../mathematics/07-softmax-cross-entropy.md)

<br>

## 무엇을 계산해야 하는가

문장 속 한 토큰의 표현을 갱신하려면 다른 토큰에서 어떤 정보를 가져올지 결정해야 한다. Query(질의, Q)는 찾으려는 특징, Key(키, K)는 비교할 특징, Value(값, V)는 전달할 특징을 담는 학습된 벡터다. 이 이름 자체가 특정 의미를 보장하는 것은 아니다. 학습 목적을 통해 projection의 역할이 정해진다.

~~~mermaid
flowchart LR
 X["Token representations"] --> Q["Query: what to compare"]
 X --> K["Key: comparison features"]
 X --> V["Value: transferable features"]
 Q --> S["Dot-product scores"]
 K --> S
 S --> A["Scale, mask, softmax"]
 A --> O["Weighted sum"]
 V --> O
~~~

<br>

## 내적을 사용하는 이유

q=(2,1), k=(3,4)이면 내적 qᵀk=2×3+1×4=10이다. 각 성분의 대응 정도를 합산한다. 벡터의 길이가 고정되었을 때 내적은 방향의 일치 정도와 비례하지만, 일반적인 attention의 Q와 K는 단위 벡터가 아니므로 cosine similarity(코사인 유사도)와 동일하지 않다.

한 토큰이 세 토큰의 키를 비교한다면 점수는 세 개다. 점수를 그대로 가중치로 쓰면 음수와 총량 변화가 생긴다. 양수이고 합이 1인 가중치를 원하고, 두 가중치의 비율이 점수 차이의 지수에 비례한다는 조건을 택하면 softmax가 유도된다.

~~~math
p_j=\frac{\exp(z_j)}{\sum_i\exp(z_i)},\qquad o=\sum_j p_jv_j
~~~

z는 점수, p는 attention weight(어텐션 가중치), o는 출력이다. 가중치는 주어진 query와 key 집합에 대한 정규화된 계수이지, 모델 설명의 진실 확률은 아니다.

<br>

## 왜 sqrt(d)를 나누는가

q와 k의 각 성분이 서로 독립이고 평균 0, 분산 1이라는 단순화된 가정을 둔다. 각 곱 q_i k_i의 평균은 0, 분산은 1이다. 독립된 d개를 합하면 분산이 d가 된다. 표준편차는 √d다.

~~~math
\operatorname{Var}\left(\frac{\sum_{i=1}^d q_i k_i}{\sqrt d}\right)=1
~~~

따라서 차원이 커지면 점수 분포가 지나치게 넓어지는 문제를 완화할 수 있다. 실제 학습된 Q와 K는 이 가정을 정확히 만족하지 않는다. QK normalization, learned temperature 등은 별도 설계다.

![차원별 내적 표준편차](assets/dot-product-scale.svg)

이 그림은 독립·단위분산 가정의 이론값이다. 실측 activation이 아니다.

<br>

## 숫자로 보는 가중합

scaled logits가 [2,1,0]이면 exp 값은 약 [7.389,2.718,1]이고 합은 11.107이다. 가중치는 [0.665,0.245,0.090]이다. V가 각각 (1,0),(0,2),(3,1)이면 출력은 (0.935,0.580)이다. 이는 새로운 단어를 선택하는 sampling이 아니라 feature를 혼합하는 내부 연산이다.

Causal mask(인과 마스크)는 미래 위치의 score를 softmax에서 제외한다. 모든 위치를 제외한 행은 일반적인 확률 분포로 정의되지 않으므로 구현에서 유효한 query와 mask 조건을 다뤄야 한다.

원전: [Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762). 다음: [Full attention](01-full-attention.md), [실행과 상태 회계](06-state-and-cost.md).
