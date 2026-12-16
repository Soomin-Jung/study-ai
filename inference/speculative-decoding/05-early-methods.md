# 2022–2024: 외부 모델에서 다중 Head와 Tree로

[목차](README.md) · [확률 보존](03-exact-sampling.md)

<br>

## Classic Speculative Sampling: 계산 단위의 전환

Leviathan et al. (2022-11 preprint, ICML 2023)과 Chen et al. (2023-02)은 작은 자기회귀 모델로 후보를 생성하고 큰 모델로 검증하는 확률적 알고리즘을 제시했다. 중요한 기여는 작은 모델을 쓰는 것 자체가 아니라, 불일치하는 분포를 보정하면서 큰 모델의 실행을 여러 token에 분담시키는 점이다.

원전: [Leviathan](https://arxiv.org/abs/2211.17192) · [Chen](https://arxiv.org/abs/2302.01318).

외부 draft의 문제는 두 모델의 weight/KV가 필요할 수 있고, draft도 K번 순차 실행하며, 목표 모델과의 분포 차이가 크면 뒤 후보를 거의 사용하지 못한다는 점이다. 정확한 후보 교정과 좋은 후보 생성은 독립적인 과제다.

<br>

## SpecInfer (2023-05): 후보가 꼭 한 줄이어야 하는가

하나의 경로가 첫 번째 위치에서 틀리면 뒤 후보가 모두 무효가 된다. SpecInfer는 여러 후보 continuation을 token tree(토큰 트리)로 묶어 target이 검증할 수 있게 했다.

~~~mermaid
flowchart TD
 R["확정 prefix"] --> A["후보 A"]
 R --> B["후보 B"]
 A --> C["A 이후 C"]
 A --> D["A 이후 D"]
 B --> E["B 이후 E"]
~~~

각 노드는 자기 조상만 참조하도록 attention mask를 구성해야 한다. 서로 다른 가지의 token을 같은 문장처럼 참조하면 잘못된 조건부 분포가 된다. 공통 prefix를 공유하면 중복 계산과 저장을 줄일 수 있으나 tree node 수가 증가하면 verification 비용도 증가한다.

원전: [SpecInfer (2023 preprint, ASPLOS 2024)](https://arxiv.org/abs/2305.09781). Tree는 proposer의 종류가 아니라 후보의 배치와 검증 topology라는 점이 핵심이다.

<br>

## Medusa (2024-01): 이미 얻은 hidden state를 활용한다

target model의 hidden representation h에서 미래 offset별 lightweight head를 사용한다. 개념적으로 p_i=softmax(f_i(h))로 다음 여러 위치의 후보를 얻는다. offset별 분류 손실을 적용하는 접근은 외부 draft model 유지 부담을 줄인다.

~~~mermaid
flowchart LR
 H["Target hidden state"] --> A["Head 1"]
 H --> B["Head 2"]
 H --> C["Head 3"]
 A --> T["Candidate tree"]
 B --> T
 C --> T
 T --> V["Target verification"]
~~~

원 논문은 base를 고정하는 Medusa-1과 함께 미세조정하는 Medusa-2를 구분하며 tree attention 및 acceptance 방식도 설명한다. 독립 head의 예측은 선택된 앞 token에 직접 조건화되지 않으므로 조합의 일관성이 약해질 수 있다. 특정 relaxed acceptance 설정과 exact sampling을 구분한다.

원전: [Medusa](https://arxiv.org/abs/2401.10774).

<br>

## Hydra (2024-02): 미래 Head가 앞의 선택을 알게 한다

Medusa의 독립 head를 순차 의존적인 draft heads로 확장한다. 앞에서 실제로 선택한 후보 token 정보를 뒤 head가 읽도록 하면 조건부 분포를 더 잘 모델링할 가능성이 있다. 대신 head 사이에 실행 의존성이 추가된다.

~~~mermaid
flowchart LR
 H["Target features"] --> A["Head 1"]
 A --> X["Selected token 1"]
 X --> B["Head 2"]
 H --> B
 B --> Y["Selected token 2"]
 Y --> C["Head 3"]
 H --> C
~~~

이 trade-off는 2026년 DSpark와 DFlash2에서도 다시 등장한다. 다만 Hydra와 DSpark는 동일한 구조가 아니며 직접적인 계승 관계를 단정하지 않는다.

원전: [Hydra](https://arxiv.org/abs/2402.05109).

<br>

## LayerSkip와 Lookahead: 외부 Drafter가 꼭 필요한가

LayerSkip (2024-04)은 early exit(조기 종료) 및 self-speculative decoding(자기 추측적 디코딩)에 적합하도록 layer dropout과 초기 층의 출력 손실을 사용하는 학습법을 제안했다. 얕은 층에서 후보를 만들고 깊은 층으로 확인하는 설계라 모델 전체 복제를 피할 수 있다. 일반 모델을 임의의 중간 layer에서 끊었을 때 같은 품질이 나온다는 보장은 없다.

Lookahead Decoding (2024-02)은 Jacobi iteration(야코비 반복)과 n-gram 후보를 활용해 별도 draft model 없이 여러 위치를 탐색한다. 외부 neural drafter가 없다는 점은 prompt lookup과 유사하지만 후보 생성 과정은 다르다.

원전: [LayerSkip](https://arxiv.org/abs/2404.16710), [Lookahead Decoding](https://arxiv.org/abs/2402.02057).

N-gram(엔그램) 및 suffix matching은 과거 token 배열에서 현재 끝부분과 일치하는 구간을 찾아 다음 토큰을 제안한다. 코드 복사, 반복 포맷, 기존 문서 재생성에 적합할 수 있다. 학습된 drafter의 일반화 능력 대신 반복 구조를 이용한다. 정확한 verifier는 proposal이 틀린 경우에도 target 분포를 지켜야 한다.

이 장의 범위는 원전 초록과 구조적 비교다. 논문의 세부 하이퍼파라미터와 benchmark는 원문을 우선한다.
