# Model architecture studies

[홈](../README.md) · [LLM](../llm/README.md) · [VLM](../vlm/README.md) · [Inference](../inference/README.md)

모델별 분석은 일반 원리를 구체적인 config, tensor shape, 학습 목표, 구현 코드, FLOPs 및 메모리 비용으로 검증하는 사례 연구다. 이관된 교재는 원전 및 checkpoint 재검증 전이며 모델 이름·버전·설정은 출처와 함께 확인한다.

| 모델 | 분석 |
|---|---|
| [DeepSeek V4](deepseek-v4/README.md) | attention, MoE, MTP, serving |
| [GLM 5.2](glm-5.2/README.md) | attention/indexing, MoE, post-training |
| [Kimi K3](kimi-k3/README.md) | hybrid attention, MoE, multimodal |
| [Kimi K3.1 / Blackwell](kimi-k3.1-blackwell/README.md) | 하드웨어, memory/cost, deployment |
| [Qwen4 35B A3B](qwen4-35b-a3b/README.md) | architecture, LM head, inference cost |

실제 운영 및 버전 migration 기록은 [temp](https://github.com/Soomin-Jung/temp)에 보존한다.
