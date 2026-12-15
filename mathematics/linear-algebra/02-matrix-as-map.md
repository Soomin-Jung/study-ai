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
