# 스칼라, 벡터, 행렬과 텐서

[목차](README.md) · [기호](../00-math-primer/02-notation.md)

<br>

## 여러 숫자를 모으는 이유

하나의 수는 scalar(스칼라), 순서를 갖는 숫자 목록은 vector(벡터)라 한다. 벡터의 성분은 위치, 색상, 모델이 학습한 특징 등 무엇이든 나타낼 수 있다. 벡터에 의미를 부여하는 것은 성분의 정의와 모델의 학습 과정이다.

matrix(행렬)는 두 축을 가진 배열이다. tensor(텐서)는 여기서는 딥러닝에서 쓰는 다차원 배열의 의미로 사용한다. 엄밀한 기하학적 텐서의 정의와는 구분한다.

~~~mermaid
flowchart LR
 S["Scalar: 3"] --> V["Vector: [2, 3]"]
 V --> M["Matrix: 2 × 3"]
 M --> T["Tensor: batch × token × feature"]
~~~

예: batch=2, token=3, hidden feature=4라면 shape [2,3,4]인 텐서는 24개의 수를 저장한다. shape의 축 순서는 연산의 의미를 결정한다. 같은 element 개수의 [6,4]와 [4,6]은 같지 않다.

<br>

## 벡터의 크기와 방향

2차원 벡터 (3,4)는 원점에서 x 방향으로 3, y 방향으로 4만큼 이동하는 화살표로 해석할 수 있다. 피타고라스 정리에서 길이 √(3²+4²)=5다. n차원으로 확장하면

~~~math
\|x\|_2=\sqrt{\sum_{i=1}^n x_i^2}
~~~

이다. 제곱합은 각 방향의 기여가 부호에 의해 상쇄되지 않게 하고, 제곱근은 길이의 단위로 돌아온다. 단위 벡터 x/||x||는 길이만 1로 바꾼다.

![벡터의 성분과 길이](../assets/vector-length.svg)

비전에서 픽셀 값과 위치, 검색에서 임베딩의 방향, 추론에서 hidden state의 크기를 각각 해석할 수 있다. [Pooling과 cosine](../../pooling/02-bi-encoder.md).

<br>

## 축의 의미와 노름

벡터 [3,4]의 L1 norm은 |3|+|4|=7, L2 norm은 5, L∞ norm은 max(|3|,|4|)=4다. 목적에 따라 길이의 정의를 바꿀 수 있다. 단위벡터 x/||x||는 x≠0에서만 정의된다. Reshape는 전체 element 수를 보존하는 배열 shape 변경이고 transpose는 축을 교환한다. 같은 메모리의 해석인지 실제 복사인지는 stride와 구현에 달려 있다.


다음 장에서 성분별 덧셈, 내적 및 투영의 의미를 설명한다.

<br>

<!-- lesson-nav:start -->
[상위 목차](README.md) · [다음: 벡터의 연산과 내적](06-vector-operations.md)
<!-- lesson-nav:end -->
