# Guardrails — 정책과 위험 판정

[홈](../README.md) · [Decision](../decision/README.md) · [Architecture](../architecture/README.md)

정책은 허용 가능한 행위의 명세, detector는 입력/출력으로부터 위험을 추정하는 구성 요소, enforcement는 실제로 허용·차단·검토를 집행하는 구성 요소다. 이 셋을 구분해야 detector의 오분류와 정책 위반을 분리할 수 있다.

~~~mermaid
flowchart TD
 A[Request] --> B[Schema and auth]
 B --> C[Cheap deterministic checks]
 C --> D{Need semantic evaluation}
 D -->|Yes| E[Classifier or LLM judgment]
 D -->|No| F[Policy decision]
 E --> F
 F --> G[Allow or deny or review]
 G --> H[Audit and metrics]
~~~

규칙 기반 검사는 빠르고 설명 가능하지만 표현의 다양성과 맥락에 취약하다. semantic classifier는 문맥을 보지만 오분류와 지연이 발생한다. cascade에서 1차 단계가 2차 검사를 필요로 하는 요청을 놓치면 이후 모델이 보완할 수 없다. 외부 tool 실행과 데이터 접근은 별도 권한 검증이 필요하며 프롬프트 검사만으로 신뢰 경계를 대체할 수 없다.

위험 확률 p, 위험을 허용하는 비용 C_FN, 정상 요청을 막는 비용 C_FP라고 하자. 단순한 두 행동 비용 모델에서 허용 비용 p C_FN, 차단 비용 (1-p) C_FP. 차단이 유리한 조건은 p>C_FP/(C_FP+C_FN). 실제 정책은 범주별 비용과 법적 요구, 불확실성, 리뷰 가능성을 함께 반영한다. 보정되지 않은 score에 이 식을 그대로 적용하지 않는다.

검증: multilingual·long context, input/output/tool path, adversarial 테스트, precision/recall, false positive/negative, calibration, p95 latency, timeout, fail-open/closed 정책, audit 데이터 최소화. 실제 기업 내부 정책 및 구성은 여기에 게시하지 않는다.

공식 자료: [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails), [OWASP GenAI Security Project](https://genai.owasp.org/).

<br>

[정책 판정과 분류 모델](policy-classification.md)
