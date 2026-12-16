# 행렬곱은 왜 행과 열을 곱하는가

[목차](README.md) · [스칼라와 텐서](01-tensor-and-matrix.md)

<br>

## 하나의 출력에 여러 입력의 영향을 반영한다

입력 x=(2,3)에 대해 y₁=2x₁+x₂, y₂=-x₁+3x₂를 계산한다고 하자. 결과는 y=(7,7)이다. 각 출력에 대한 계수를 행으로 모으면

~~~math
W=\begin{bmatrix}2&1\\-1&3\end{bmatrix},\quad
x=\begin{bmatrix}2\\3\end{bmatrix},\quad Wx=\begin{bmatrix}7\\7\end{bmatrix}
~~~

이다. 행렬곱의 행과 열을 곱하고 더하는 연산은 각 출력에 대한 가중합을 한 번에 표현하는 방법이다.

<br>

## 행렬을 연속 적용하면

$A$가 $h\times d$, $B$가 $m\times h$인 행렬이고 $x$가 성분 $d$개인 열벡터라고 하자. 각 중간 출력을 다음 식에 직접 대입하면

~~~math
z_i=\sum_{j=1}^h B_{ij}\left(\sum_{k=1}^d A_{jk}x_k\right)
=\sum_{k=1}^d\left(\sum_{j=1}^h B_{ij}A_{jk}\right)x_k.
~~~

유한한 항을 전개한 뒤 같은 입력 $x_k$에 붙는 계수를 모았다. 괄호 안이 바로 $BA$의 $i$행 $k$열이다. 따라서 합성이 곱으로 표현되는 이유를 결합법칙에 기대지 않고도 알 수 있다. 전치 $A^T$는 행과 열을 바꿔 $(A^T)_{ij}=A_{ji}$로 만든다. 위 괄호에서 두 남은 첨자를 교환하면 $(BA)^T=A^TB^T$다. 배치에서 행벡터로 같은 변환을 나타낼 때 곱 순서까지 뒤집는 근거다.

y=Ax, z=By라면 z=B(Ax). 결합법칙에 의해 (BA)x가 같은 결과를 준다. 이것이 행렬곱으로 선형변환을 합성할 수 있는 이유다. 반대로 AB와 BA가 항상 같지는 않다. 회전한 뒤 한 축을 확대하는 것과 먼저 확대하고 회전하는 것은 다른 결과를 만들 수 있다.

~~~mermaid
flowchart LR
 X["x: d_in"] --> A["A: h × d_in"]
 A --> H["h"]
 H --> B["B: d_out × h"]
 B --> Y["y: d_out"]
 X -. "equivalent linear map BA" .-> Y
~~~

<br>

## LLM에서 shape를 따라가기

딥러닝에서 batch row-vector 관례를 쓰면 X[B,d]와 W[d,h]의 곱은 Y[B,h]다. 행렬곱은 공통 축 d를 합산해 없애고 나머지 B와 h를 유지한다. input token마다 같은 변환 W를 적용하는 projection이다.

선형변환을 여러 번 이어도 전체는 선형변환이다. Bias를 추가한 affine 변환도 마찬가지로 affine으로 합칠 수 있다. 그러므로 신경망에는 [비선형 활성화](../activations/README.md)나 attention 등의 비선형 연산이 필요하다.

[TP 분할의 원리](../../deployment/parallelism-and-kv.md) · [GPU GEMM](../../hardware/cuda/05-gemm-tiling.md).

<br>

## 원소 단위의 일반화

A∈R^(m×k), B∈R^(k×n)에서 C=AB라 하면 C_ij=Σ_{r=1}^k A_ir B_rj이다. i와 j는 남는 축, r은 합산되는 공통 축이다. m×n개 출력에 각각 k번 곱셈과 k-1번 덧셈이 필요하므로 일반 dense 연산의 scalar FLOP 수는 mn(2k-1), multiply-add를 2로 세는 근사는 2mnk이다. element-wise product는 공통 축을 합산하지 않는다. [기저와 역행렬](04-basis-and-inverse.md).

<br>

<!-- lesson-nav:start -->
[이전: 벡터의 연산과 내적](06-vector-operations.md) · [상위 목차](README.md) · [다음: 연립방정식과 행렬](07-linear-systems.md)
<!-- lesson-nav:end -->
