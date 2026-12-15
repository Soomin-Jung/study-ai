# ColBERT (2020)

Khattab & Zaharia · [원전](https://arxiv.org/abs/2004.12832)

검토 범위: 공개 초록 및 핵심 아이디어의 독립 해설. 논문 전체의 실험 재현은 아님.

<br>

## 문제와 해법

문서의 정보를 한 벡터에 압축하면 세부 token의 의미를 잃을 수 있다. ColBERT는 query와 문서를 독립 인코딩하되 token 표현을 유지하고 검색 시점에 상호작용한다.

~~~math
s(Q,D)=\sum_{i=1}^{|Q|}\max_{1\le j\le |D|}q_i^Td_j
~~~

q₁=(1,0), q₂=(0,1), d₁=(0.8,0.6), d₂=(0,1)이면 각 query token의 최대 내적은 0.8과 1이다. 합은 1.8이다. 서로 다른 query token이 동일한 문서 token을 선택하는 것도 가능하다.

문서 표현을 사전 계산할 수 있지만 여러 token 벡터를 저장하고 비교해야 한다. 인덱스의 memory 및 pruning 비용이 새롭게 발생한다. [Late interaction](../pooling/03-cross-and-late-interaction.md).
