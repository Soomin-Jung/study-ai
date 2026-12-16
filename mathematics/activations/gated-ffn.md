# GLU와 SwiGLU: 게이트가 있는 FFN

[목차](README.md) · [SiLU](silu.md) · [GELU](gelu.md)

<br>

## 단순 활성화에서 입력별 조절로

Feed-Forward Network(순전파 신경망, FFN)의 두 선형변환 사이에 비선형 함수를 둔다. Gated Linear Unit(게이트 선형 유닛, GLU)은 입력에서 두 경로를 만들고 하나가 다른 하나를 성분별로 조절한다. gate 값이 0이면 해당 성분을 막고, 1이면 그대로 통과한다. sigmoid 대신 SiLU를 사용한 SwiGLU는 gate가 0~1로 제한되지 않는다.

~~~math
g=\mathrm{SiLU}(xW_g),\quad u=xW_u,\quad
y=(g\odot u)W_d
~~~

⊙는 같은 위치끼리 곱하는 Hadamard product(아다마르 곱)이다. x가 [B,d], W_g,W_u가 [d,h], W_d가 [h,d]라면 두 중간 결과는 [B,h]이고 출력은 [B,d]다.

~~~mermaid
flowchart LR
 X["x: B × d"] --> G["gate projection"]
 X --> U["up projection"]
 G --> S["SiLU"]
 S --> M["element-wise multiply"]
 U --> M
 M --> D["down projection"]
~~~

<br>

## 왜 중간 차원을 줄이는가

기존 FFN이 d→4d→d이면 weight는 약 8d²개다. SwiGLU는 3개의 projection을 갖는다. gate/up/down의 중간 차원 h를 8d/3 근처로 잡으면 3dh≈8d²가 되어 parameter budget을 맞출 수 있다. 실제 모델은 정렬 조건에 따라 차원을 다르게 고른다.

원전: [GLU Variants Improve Transformer, Shazeer (2020)](https://arxiv.org/abs/2002.05202). 이 논문은 Transformer FFN에서 게이트 변형을 비교한다. 현재 모델의 실제 품질 차이는 별도 실험으로 판단해야 한다.

<br>

## 두 갈래의 gradient와 연산량

m=g⊙u에서 scalar loss L의 각 성분 gradient는 ∂L/∂g_i=(∂L/∂m_i)u_i, ∂L/∂u_i=(∂L/∂m_i)g_i다. $a=xW_g$라 놓고 $s$를 SiLU, $d_m$을 $m$에 대한 손실 기울기 배열이라 쓰자. 한 입력이 두 경로에 모두 쓰였으므로 입력 기울기는

~~~math
d_x=((d_m\odot u)\odot s'(a))W_g^T+(d_m\odot g)W_u^T.
~~~

두 괄호가 모두 $B\times h$이고 전치된 행렬은 $h\times d$라서 두 결과를 합할 수 있다. $g_i=0$이면 해당 위치에서 $u_i$ 쪽 기여는 사라지지만 $u_i$와 $s'(a_i)$가 0이 아니면 게이트 쪽 기여는 남을 수 있다. 두 projection이 각각 학습되므로 gate와 value가 상호작용한다. bias 없는 row-vector 관례에서 B개 토큰, hidden d, 중간 h이면 3개 행렬의 GEMM FLOPs는 multiply-add=2 기준 약 6Bdh다. activation과 곱셈은 별도 비용이다. 원래 GLU의 sigmoid gate와 SiLU gate를 구별한다. [연쇄법칙](../calculus/02-chain-rule.md).

<br>

<!-- lesson-nav:start -->
[이전: SiLU](silu.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
