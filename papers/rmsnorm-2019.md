# Root Mean Square Layer Normalization (2019)

Zhang & Sennrich · [원전](https://arxiv.org/abs/1910.07467)

검토 범위: 공개 초록 및 핵심 아이디어의 독립 해설. 논문 전체의 실험 재현은 아님.

<br>

## 문제와 해법

LayerNorm에서 평균을 제거하는 과정이 반드시 필요한지 질문한다. RMSNorm은 평균 제곱의 제곱근만 사용하여 입력의 scale을 제어한다.

~~~math
r(x)=\sqrt{\frac1n\sum_i x_i^2},\qquad \frac{cx}{r(cx)}=\frac{x}{r(x)}\quad(c>0,\ x\ne0)
~~~

ε와 학습 scale을 생략한 식은 양의 배율에 대한 불변성을 보여준다. 공통 상수의 덧셈에 대한 불변성은 없다. 저자는 당시 다양한 모델에서 성능이 비슷하면서 계산 시간이 감소하는 결과를 보고했다. 현대 GPU의 fused kernel에서도 같은 개선률이 재현된다는 의미는 아니다.

[정규화](../mathematics/normalization/README.md) · [GPU reduction과 fusion](../hardware/cuda/08-llm-kernels.md).
