# 학습 경로

[홈](../README.md) · [개념 인덱스](../concepts/README.md)

진도보다 설명 능력을 기준으로 한다. 각 경로에서 식을 유도하고, 작은 수치 예제를 계산하고, 코드를 검증하고, 실제 시스템 제약을 설명할 수 있으면 다음으로 이동한다.

| 경로 | 순서 | 도달 목표 |
|---|---|---|
| 수학에서 LLM | [수학](../mathematics/README.md) → [AI](../ai/README.md) → [LLM](../llm/README.md) | logit, softmax, CE, QKV와 attention을 직접 유도 |
| 픽셀에서 의미 | [수학](../mathematics/README.md) → [VLM](../vlm/README.md) → [Pooling](../pooling/README.md) | patch, encoder, contrastive loss, 이미지 검색 비교 |
| 검색에서 판단 | [Pooling](../pooling/README.md) → [Decision](../decision/README.md) → [Guardrails](../guardrails/README.md) | ranking과 probability, 정책 threshold의 차이 |
| GPU에서 서비스 | [Hardware](../hardware/README.md) → [Inference](../inference/README.md) → [Deployment](../deployment/README.md) → [Architecture](../architecture/README.md) | FLOPs/bytes/통신, queue와 SLO를 연결 |
| 논문에서 배포 | [Models](../models/README.md) → [Inference](../inference/README.md) → [Deployment](../deployment/README.md) | config에서 가중치, KV 용량, 병목 가설 도출 |

학습 기록은 읽은 파일 수 대신 다음 질문으로 남긴다. 정의 없이 설명할 수 있는가? 식의 다른 선택을 비교할 수 있는가? 숫자로 예측하고 실측으로 반증할 수 있는가?
