# Softmax와 cross entropy는 왜 이 형태인가

[수학 목차](README.md) · [지수·로그](00-functions-exponents-logarithms.md) · [조건부 확률](06-probability-from-events.md)

<br>

## 점수에서 분포로

logit z_i는 제한되지 않은 실수다. 확률은 음수가 아니며 합이 1이어야 한다. 단순 합으로 나누면 음수 및 0분모 문제가 있고 제곱은 부호와 순서를 잃는다. max만 선택하면 학습에 유용한 연속적 차이 정보를 잃는다.

두 후보의 확률비가 logit 차이에 지수적으로 의존하도록 p_i/p_j=exp(z_i-z_j)로 놓을 수 있다. 그러면 p_i=C exp(z_i), Σp_i=1에서 C=1/Σexp(z_j). softmax가 유도된다. 특정 요구 조건에 맞춘 선택이지 유일한 분포 변환은 아니다.

~~~math
p_i=\frac{\exp(z_i)}{\sum_j\exp(z_j)}
~~~

![Temperature에 따른 softmax](assets/softmax-temperature.svg)

그래프는 두 후보 score의 차이 Δ=z₁-z₂와 첫 후보 확률의 관계다. p₁=1/(1+exp(-Δ/T)). 작은 T는 차이를 증폭하고 큰 T는 분포를 평평하게 한다. T=0은 식의 정의역 밖이며 greedy와 구분한다.

<br>

## 왜 정답 확률에 -log를 붙이는가

정답이 one-hot y이고 모델 분포 p일 때 categorical likelihood는 정답 확률이다. 독립 샘플을 가정한 데이터 likelihood는 각 샘플의 likelihood를 곱한다. 이를 최대화하는 것과 log likelihood 최대화는 로그가 증가함수이므로 동치다. 음수 로그를 취하면 loss 최소화로 바뀐다.

~~~math
L=-\sum_i y_i\ln p_i
~~~

정답 index k일 때 L=-ln p_k=-z_k+lnΣexp(z_j). 이 이산 categorical likelihood는 0~1이고 log는 음수 또는 0이므로 negative log-likelihood는 0 이상이다. 연속 확률밀도 likelihood에는 같은 범위 제한이 없다.

<br>

## 미분의 의미

~~~math
\frac{\partial L}{\partial z_j}=-y_j+\frac{e^{z_j}}{\sum_i e^{z_i}}=p_j-y_j
~~~

정답 확률이 낮으면 정답 logit에 큰 음수 gradient가 걸리고, 과대 평가한 오답에는 양수가 걸린다. gradient descent는 이 방향을 반대로 이동한다. 실제 weight gradient는 chain rule을 통해 계산된다.

logits [2,1,0], 정답 두 번째라면 p≈[.665,.245,.090], loss≈1.4076, gradient≈[.665,-.755,.090]. z에 대한 gradient 합은 0이며 이는 공통 상수 이동 불변성과 연결된다.

<br>

## 안정적인 계산

exp(1000)은 일반적인 FP64 범위를 넘는다. m=max z를 빼면 모든 exp 인수가 0 이하가 된다.

~~~math
\mathrm{LSE}(z)=m+\ln\sum_i e^{z_i-m},\qquad
\ln p_i=z_i-\mathrm{LSE}(z)
~~~

안정적인 log-softmax를 직접 계산하면 overflow/underflow 문제를 줄인다. 모델 weight가 FP8이어도 reduction/accumulator dtype은 구현에 따라 다르다.

여기서도 계산 순서가 영향을 준다. $z=(10^{20},10^{20})$이면 두 확률은 정확히 절반이다. 그런데 64비트 부동소수점에서 $m+\ln2$는 $m$으로 반올림될 수 있다. 이 값을 빼면 로그 확률이 둘 다 0으로 계산된다. 먼저 중심을 옮긴 뒤 다음 식으로 계산하면 큰 수에 작은 보정량을 더했다 빼는 과정이 사라진다.

~~~math
\ln p_i=(z_i-m)-\ln\sum_j e^{z_j-m}.
~~~

같은 예에서 첫 괄호는 0, 둘째 항은 $\ln2$라서 두 로그 확률이 $-\ln2$로 복원된다. 모든 점수가 유한하고 후보가 하나 이상이라는 가정에서 최댓값에 대응하는 항이 1이라 분모가 0이 되지 않는다. 모든 후보가 마스킹되어 점수가 전부 음의 무한대라면 이 계산의 전제가 깨진다.

Target q가 확률분포이면 H(q,p)=-Σq_i ln p_i. KL(q||p)=H(q,p)-H(q). target이 고정되면 cross entropy 최소화와 KL 최소화가 동치다. KL은 일반적인 거리(metric)가 아니며 비대칭이다.

연결: [Bi-encoder](../pooling/02-bi-encoder.md), [CLIP](../pooling/04-vision-embedding.md), [분산 online softmax](../deployment/parallelism-and-kv.md), [LLM 학습](../llm/04-training-and-reasoning.md).

<br>

## Softmax Jacobian의 유도

S=Σ exp(z_i)라고 쓰면 ∂p_i/∂z_j=(δ_ij exp(z_i)S-exp(z_i)exp(z_j))/S²=p_i(δ_ij-p_j)다. δ_ij는 두 index가 같을 때만 1이다. y가 합 1인 고정 target 분포이면 L=-Σ y_i ln p_i이므로 ∂L/∂z_j=-Σ y_i(δ_ij-p_j)=p_j-y_j다. z/T를 사용하면 z에 대한 미분에 1/T가 추가된다.

Perplexity(퍼플렉서티)는 평균 negative log-likelihood가 nat 단위일 때 exp(mean loss)다. 비교 시 tokenizer, 데이터와 평균 대상이 같아야 한다. [정보이론](probability-statistics/03-information-theory.md).

<br>

<!-- lesson-nav:start -->
[이전: 조건부 확률](06-probability-from-events.md) · [수학 목차](README.md) · [다음: Rank와 LoRA](08-linear-maps-and-rank.md)
<!-- lesson-nav:end -->
