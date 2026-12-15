# 요청 오케스트레이션과 Agentic 서비스

[아키텍처](README.md) · [요청 생애주기](request-lifecycle.md)

<br>

## Model API와 agent의 차이

Model API는 입력을 model inference에 전달하고 응답을 반환하는 계약이다. Agent(에이전트)는 모델을 여러 번 호출하고 도구 실행, 외부 데이터 조회, 상태 관리를 조합할 수 있다. 모델이 tool call을 제안한다는 사실만으로 실제 실행 권한이 주어지는 것은 아니다.

~~~mermaid
sequenceDiagram
 participant C as Client
 participant G as Gateway and auth
 participant A as Orchestrator
 participant R as Router
 participant E as Engine
 participant T as Tool execution
 C->>G: Request and deadline
 G->>A: Authorized request
 A->>R: Model call
 R->>E: Select endpoint
 E-->>A: Proposed tool call
 A->>T: Validate authorization and arguments
 T-->>A: Result
 A->>R: Model call with result
 R->>E: Inference
 E-->>A: Final output
 A-->>C: Response and usage
~~~

이 그림은 여러 구현에서 가능한 논리적 흐름이다. 모델 API가 직접 tool execution을 담당하는 구현도 있으므로 실제 경계를 문서화한다.

<br>

## 상태와 실행의 수명

Conversation state는 메시지와 이전 도구 결과, execution state는 실행 중인 workflow와 step, model state는 KV cache 등 모델 내부의 상태다. 수명, 저장 위치, 권한이 다르다. cache hit로 model state를 재사용한다고 tool의 부작용을 재실행해도 된다는 뜻은 아니다.

취소, deadline, retries, idempotency key, step budget, tool 권한을 요청 단위로 연결한다. Tool 결과는 외부의 신뢰되지 않은 데이터일 수 있으므로 모델에게 전달되는 내용을 명령으로 자동 해석하지 않도록 시스템 경계를 설정한다.

<br>

## 비용과 관측

하나의 사용자 요청이 여러 내부 model call을 만들면 사용자 요청 수와 엔진 요청 수는 다르다. Trace(분산 추적)에서 parent request와 child span을 연결하고 각 model call의 input/output usage와 tool 비용을 계정에 반영한다. retry로 인한 비용을 누구에게 청구하는지는 별도의 계약이다.

[라우팅 및 캐시](routing-cache.md) · [Guardrail 정책](../guardrails/policy-classification.md).
