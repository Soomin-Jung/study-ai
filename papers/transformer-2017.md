# Attention Is All You Need (2017)

Vaswani et al. · [원전](https://arxiv.org/abs/1706.03762)

검토 범위: 공개 초록 및 핵심 아이디어의 독립 해설. 논문 전체의 실험 재현은 아님.

<br>

## 문제와 해법

순환 모델은 앞 위치의 상태 계산이 끝나야 다음 위치를 계산할 수 있다. Transformer는 각 위치의 표현을 attention으로 결합한다. 학습 중 여러 위치를 병렬 처리할 수 있다는 점이 중요한 변화다.

~~~math
A=\mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
~~~

Query(질의), Key(키), Value(값)는 학습된 선형변환의 결과다. 독립적이고 평균 0, 분산 1인 Q,K 성분을 가정하면 내적의 분산은 d_k다. √d_k로 나누면 분산이 1이 된다. 이는 scale의 설계 동기이며 실제 hidden state가 독립이라는 보장은 없다.

원 논문의 실험은 기계번역 encoder-decoder 모델이다. 현대 decoder-only 모델, grouped-query attention 및 KV cache 운영의 세부 동작은 별도의 후속 연구다. [Attention](../llm/attention/01-full-attention.md) · [Softmax](../mathematics/07-softmax-cross-entropy.md).
