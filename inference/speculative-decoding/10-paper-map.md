# Speculative Decoding 논문 지도

[목차](README.md)

날짜는 최초 공개일 또는 명시된 기술 공개일이다. 화살표는 해결하려는 문제의 연결이며 모든 화살표가 직접 인용 관계를 뜻하지 않는다.

~~~mermaid
flowchart TD
 A["2022–23: exact draft–verify"] --> B["2023: SpecInfer tree"]
 A --> C["2024: Medusa multiple heads"]
 C --> D["2024: Hydra dependent heads"]
 A --> E["2024: EAGLE feature autoregression"]
 E --> F["2024: EAGLE-2 dynamic tree"]
 F --> G["2025: EAGLE-3 rollout training"]
 A --> H["2024: MTP training"]
 H --> I["2024: DeepSeek-V3 sequential MTP"]
 A --> J["2024: LayerSkip / Lookahead"]
 G --> K["2026: P-EAGLE"]
 G --> L["2026: DFlash block drafting"]
 L --> M["2026: DSpark"]
 L --> N["2026: xPress / DFlash 2"]
 M --> O["2026: Wavefront"]
 N --> O
 K --> P["Overlap drafting and verification"]
 L --> P
~~~

<br>

## 원전과 설명의 연결

| 최초 공개 | 연구 | 해결하려는 문제 | 연결 교재 |
|---|---|---|---|
| 2022-11 | [Leviathan et al.](https://arxiv.org/abs/2211.17192) | target 분포를 보존하며 여러 토큰 확정 | [정확 샘플링](03-exact-sampling.md) |
| 2023-02 | [Chen et al.](https://arxiv.org/abs/2302.01318) | parallel scoring과 보정 | [정확 샘플링](03-exact-sampling.md) |
| 2023-05 | [SpecInfer](https://arxiv.org/abs/2305.09781) | 여러 continuation의 tree 검증 | [초기 발전](05-early-methods.md) |
| 2024-01 | [Medusa](https://arxiv.org/abs/2401.10774) | 외부 모델 대신 offset head | [초기 발전](05-early-methods.md) |
| 2024-01 | [EAGLE](https://arxiv.org/abs/2401.15077) | feature 예측 불확실성 | [EAGLE 계보](06-eagle-family.md) |
| 2024-02 | [Lookahead](https://arxiv.org/abs/2402.02057) | 별도 neural drafter 없이 병렬 탐색 | [초기 발전](05-early-methods.md) |
| 2024-02 | [Hydra](https://arxiv.org/abs/2402.05109) | 독립 head의 의존성 부족 | [초기 발전](05-early-methods.md) |
| 2024-04 | [LayerSkip](https://arxiv.org/abs/2404.16710) | early exit와 자기 추측 | [초기 발전](05-early-methods.md) |
| 2024-04 | [MTP](https://arxiv.org/abs/2404.19737) | 여러 미래 위치의 학습 신호 | [MTP와 병렬화](07-mtp-and-parallel.md) |
| 2024-06 | [EAGLE-2](https://arxiv.org/abs/2406.16858) | context-aware tree 예산 | [EAGLE 계보](06-eagle-family.md) |
| 2024-12 | [DeepSeek-V3](https://arxiv.org/abs/2412.19437) | sequential MTP architecture | [MTP와 병렬화](07-mtp-and-parallel.md) |
| 2025-03 | [EAGLE-3](https://arxiv.org/abs/2503.01840) | feature constraint 제거와 rollout 학습 | [EAGLE 계보](06-eagle-family.md) |
| 2026-02 | [P-EAGLE](https://arxiv.org/abs/2602.01469) | 병렬 drafting 및 긴 context 학습 | [MTP와 병렬화](07-mtp-and-parallel.md) |
| 2026-02 | [DFlash](https://arxiv.org/abs/2602.06036) | block-parallel proposal | [MTP와 병렬화](07-mtp-and-parallel.md) |
| 2026-07 | [DSpark](https://arxiv.org/abs/2607.05147) | 경량 순차 보정과 confidence scheduling | [DSpark](08-dspark.md) |
| 2026-08 | [xPress](https://arxiv.org/abs/2608.02438) | 병렬 causal refinement | [최근 연구](09-frontier-2026.md) |
| 2026-08 | [DFlash 2](https://inco.ai/blog/dflash2/) | selector와 local dynamic convolution | [최근 연구](09-frontier-2026.md) |
| 2026-08 | [VAT](https://arxiv.org/abs/2608.30135) | 검증 생존 여부를 학습에 반영 | [최근 연구](09-frontier-2026.md) |
| 2026-11 | [Wavefront](https://arxiv.org/abs/2611.31638) | low-rank base와 병렬 인과 정제 | [최근 연구](09-frontier-2026.md) |
| 2026-11 | [PaPaSpec](https://arxiv.org/abs/2611.37439) | draft·verify overlap | [최근 연구](09-frontier-2026.md) |
| 2026-12 | [HeadStart](https://arxiv.org/abs/2612.06227) | verifier-guided overlap | [최근 연구](09-frontier-2026.md) |

<br>

## 리뷰 범위

정확 샘플링 및 비용은 수식 독립 유도, EAGLE-3·DFlash·DSpark·Wavefront는 공개 HTML 본문과 핵심 구조 확인, 초기 및 기타 연구는 원전 초록과 개념 비교를 중심으로 작성했다. 모든 논문의 실험을 재현하거나 세부 수식 전체를 검증한 것은 아니다. 최신 엔진의 실제 지원 여부는 공식 문서와 정확한 source revision을 확인한다.
