# 모델의 연산과 자원 회계

[개론](README.md) · [행렬곱](../../mathematics/linear-algebra/02-matrix-as-map.md) · [GEMM](../../hardware/cuda/05-gemm-tiling.md)

<br>

## 모델 크기와 토큰당 계산량은 다르다

Parameter(매개변수)는 학습된 숫자의 개수다. Dense model(밀집 모델)은 대부분의 layer weight를 각 토큰에 사용한다. Mixture of Experts(전문가 혼합, MoE)는 일부 expert를 선택하므로 전체 parameter 수와 활성 parameter 수가 달라진다.

행렬 W가 d×h이고 x가 1×d라면 xW의 출력 h개마다 d번 곱하고 더한다. multiply-add를 2 FLOPs로 세면 약 2dh FLOPs다. 선형 weight의 활성 parameter 수 N_active에 대해 2N_active는 토큰당 선형 연산 근사치다. embedding lookup, attention pair, normalization, routing, logits, shared expert, SD는 별도 산정한다.

가상 35B 전체/3B 활성 MoE에서 3B가 모두 선형 weight라면 약 6 GFLOP/token이다. 전체 전문가가 HBM에 상주하면 이상적 FP8 weight payload는 35 GB다. 3 GB만 필요하다는 결론은 틀리다.

<br>

## Prefill과 decode는 같은 weight를 다른 shape로 계산한다

Prefill(프리필)은 여러 prompt token의 상태를 만들고 Decode(디코드)는 그 상태를 참조해 새 token을 생성한다. X[M,d]W[d,h]에서 M은 이번 iteration의 query token 수다. weight bytes dhb, activation과 출력을 제외한 산술 집약도 I=2Mdh/(dhb)=2M/b FLOP/byte. BF16 b=2면 I≈M이다. MoE에서는 expert별 M이 작거나 불균등할 수 있다.

<br>

## Roofline: 물리적 상한

F FLOP의 연산, B bytes의 이동, peak 연산률 P, 대역폭 W에서 이상적 시간 하한은 max(F/P,B/W)다. 이는 완전 overlap을 가정한 하한이다.

~~~math
I=F/B,\qquad P_{\mathrm{achievable}}\le\min(P,IW)
~~~

![가상 장치의 roofline](assets/roofline.svg)

P=100 TFLOP/s, W=2 TB/s의 가상 GPU는 경계가 50 FLOP/byte다. I=10이면 이상 상한 20 TFLOP/s, I=100이면 100 TFLOP/s다. 실제 kernel 효율, 통신, clock, 메모리 계층에 따라 낮아진다.

HBM(High Bandwidth Memory, 고대역폭 메모리)은 weight, runtime/activation/workspace, CUDA Graph, KV/state pool, 통신 buffer와 reserve에 쓰인다. 분산 배포에서는 가장 먼저 포화되는 rank가 용량을 제한한다.

[Attention 상태와 비용](../../llm/attention/06-state-and-cost.md) · [GPU profiling](../../hardware/cuda/09-profiling.md).
