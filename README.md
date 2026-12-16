# AI Engineering Encyclopedia

수학적 원리부터 모델의 학습과 추론, 하드웨어, 분산 서빙, 서비스 아키텍처까지 연결하는 기술 지식 체계다. 공식이나 설정값을 외우는 대신 **문제 정의 → 대안 → 수식 유도 → 계산 → 구현 → 검증** 순서로 이해한다.

[학습 지도](learning-paths/README.md) · [개념 인덱스](concepts/README.md) · [작성 규약](CONTRIBUTING.md)

~~~mermaid
flowchart TD
  M[Mathematics] --> A[AI fundamentals]
  M --> H[Hardware and computer systems]
  A --> L[LLM]
  A --> V[VLM]
  A --> R[Pooling and retrieval]
  A --> D[Decision]
  D --> G[Guardrails]
  L --> I[Inference and runtime]
  V --> I
  R --> I
  H --> I
  S[Computer systems and OS] --> I
  S --> O
  I --> O[Deployment optimization]
  H --> O
  O --> P[Platform architecture]
  G --> P
  D --> P
  R --> P
~~~

화살표는 대표 선수 관계다. 상위 기술에서 막히면 하위 개념으로 내려갔다가 원래 문제로 돌아온다. 하드웨어와 수학은 서로 다른 기반 축이다.

| 분야 | 핵심 질문 |
|---|---|
| [Mathematics](mathematics/README.md) | 왜 이 식을 선택했는가? 그래프와 수치의 의미는? |
| [AI fundamentals](ai/README.md) | 표현, 손실, 학습, 일반화는 어떻게 이루어지는가? |
| [LLM](llm/README.md) | 언어의 확률 모델과 Transformer는 어떻게 발전했는가? |
| [VLM](vlm/README.md) | 픽셀과 언어를 어떻게 연결하는가? |
| [Pooling & retrieval](pooling/README.md) | 벡터, 검색, 점수, 순위는 어떻게 만들어지는가? |
| [Decision](decision/README.md) | 불확실성 아래 어떻게 행동을 선택하는가? |
| [Guardrails](guardrails/README.md) | 위험을 탐지하고 정책을 어떻게 집행하는가? |
| [Inference](inference/README.md) | 한 요청의 텐서와 상태가 엔진 안에서 어떻게 움직이는가? |
| [Deployment](deployment/README.md) | 자원 분할, 캐시, 전송과 SLO를 어떻게 최적화하는가? |
| [Architecture](architecture/README.md) | 요청의 전체 생애주기와 제어면을 어떻게 설계하는가? |
| [Computer Systems & OS](systems/README.md) | CPU, Linux, NUMA, fabric과 자원 격리는 어떻게 연결되는가? |
| [Hardware](hardware/README.md) | 실제 연산과 데이터 이동은 어디서 일어나는가? |
| [Models](models/README.md) | 일반 원리를 실제 모델의 shape·코드·비용으로 어떻게 검증하는가? |

## 범위

이 저장소는 공개 학술·기술 지식의 정본이다. 실제 운영 계약, 비공개 환경과 프로젝트 기록은 이 교재의 범위에 포함하지 않는다. 교재의 완성도와 최신성은 별도로 관리하며, 검증하지 않은 모델 스펙과 버전별 사실은 확정하지 않는다.

<br>

## 원전 논문

[논문 리뷰](papers/README.md) — Transformer부터 RMSNorm, SBERT, ColBERT, CLIP, FlashAttention, PagedAttention, DistServe까지.
