# Multi-Token Prediction과 병렬 Drafter

[목차](README.md) · [EAGLE 계보](06-eagle-family.md) · [활성화 및 게이트](../../mathematics/activations/README.md)

<br>

## MTP: 학습 목적과 추론 최적화를 구분하기

Multi-Token Prediction(다중 토큰 예측, MTP)은 모델이 다음 한 token뿐 아니라 여러 미래 token에 대한 학습 신호를 받게 하는 방식이다. Gloeckle et al. (2024-04)은 공유 trunk의 representation 위에 독립 output head를 사용했다. 개념적인 loss는

~~~math
L=\sum_{k=1}^{K}w_k[-\ln p_k(x_{t+k}\mid x_{\le t})]
~~~

이다. w_k는 각 offset의 비중이다. 여러 미래 위치를 예측하도록 하면 현재 representation이 장기적인 정보를 담도록 유도할 수 있다는 가설이다. 모든 MTP가 같은 head 구조를 사용하지는 않는다.

DeepSeek-V3(2024-12)는 순차적 MTP 모듈을 제시했다. 이전 depth representation과 다음 token의 embedding을 결합하므로 독립 offset head와 다르다. 학습 때 true future token을 사용할 수 있지만 SD 추론에서는 draft로 얻은 token을 사용한다.

~~~mermaid
flowchart LR
 H["Base hidden"] --> C["Combine with next token embedding"]
 E["Next token embedding"] --> C
 C --> M["MTP module"]
 M --> L["Shared output head"]
 L --> X["Further token"]
~~~

MTP weight는 모델의 학습 architecture에 포함될 수 있고 SD는 이를 추론 중 proposer로 활용하는 방식이다. 보조 모듈이 있다고 무조건 여러 토큰을 병렬 생성할 수 있는 것은 아니다.

원전: [Better & Faster Large Language Models via Multi-token Prediction](https://arxiv.org/abs/2404.19737), [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437).

<br>

## P-EAGLE (2026-02-01): EAGLE의 Draft를 한 번에 실행

P-EAGLE(Parallel-Drafting EAGLE, 병렬 초안 EAGLE)은 학습 가능한 공유 hidden state를 사용해 EAGLE의 미래 token 위치를 병렬로 예측한다. 연구는 긴 sequence에서 여러 예측 위치를 함께 학습할 때 attention mask와 activation 비용이 커지는 문제도 다룬다. mask 사전 계산과 sequence partition을 사용해 훈련을 확장한다.

원전: [P-EAGLE](https://arxiv.org/abs/2602.01469). 저자들은 vLLM에서 GPT-OSS와 Qwen3-Coder 계열을 사용한 실험에서 EAGLE-3 대비 1.10–1.36배 가속을 보고했다. [vLLM 구현 소개](https://vllm-project.github.io/2026/03/13/p-eagle.html).

<br>

## DFlash (2026-02): Block Diffusion의 아이디어

Block Diffusion(블록 확산)은 미래 위치를 mask token 등으로 표현한 블록을 함께 처리하는 접근이다. DFlash는 lightweight drafter가 target의 풍부한 hidden context를 조건으로 사용하고, 블록 내부의 mask 위치를 non-causal attention(비인과 어텐션)으로 함께 처리하여 미래 후보들을 한 번의 draft forward에서 생성한다. 여기서 block 내부의 양방향 계산은 확정하지 않은 후보를 만들기 위한 것이며 target의 causal verification을 대체하지 않는다.

~~~mermaid
flowchart LR
 H["Target context features"] --> D["Block drafter"]
 A["Anchor token"] --> D
 M1["Mask position 1"] --> D
 M2["Mask position 2"] --> D
 M3["Mask position 3"] --> D
 D --> X1["Logits at pos 1"]
 D --> X2["Logits at pos 2"]
 D --> X3["Logits at pos 3"]
~~~

순차 EAGLE-3가 K번 draft forward를 수행하는 경우와 달리 한 번의 block forward를 사용한다. 그렇다고 연산량이 K와 무관한 것은 아니다. query positions, attention, LM head의 계산량은 증가할 수 있다.

<br>

## 왜 Suffix Decay가 생기는가

가상의 target이 두 문구 A B와 C D를 각각 50% 확률로 생성한다고 하자. offset별 주변분포는 첫 위치 A/C, 둘째 B/D가 각각 반반이다. 두 위치에서 독립 샘플링하면 A B, A D, C B, C D가 각각 25%가 된다. 절반은 target이 결코 생성하지 않는 조합이다. marginal prediction(주변분포 예측)이 정확해도 joint distribution(결합분포)이 맞는 것은 아니다.

![독립적인 미래 예측과 실제 결합 확률](assets/joint-vs-marginal.svg)

이 예는 cross-mode collision(서로 다른 문맥 갈래의 충돌)의 단순화된 설명이다. 뒤로 갈수록 앞 후보가 실제로 무엇이 되었는지 모르는 문제가 누적될 수 있다. 논문에서 실제 suffix decay의 정도는 모델·task·sampling 조건에 의존한다.

원전: [DFlash](https://arxiv.org/html/2602.06036). 논문은 여러 실험에서 6배 이상 lossless acceleration을 보고하지만 이는 논문의 비교 조건에 한정된다. [DSpark](08-dspark.md)는 병렬 backbone을 유지하며 토큰 의존성과 verification budget을 개선한다.
