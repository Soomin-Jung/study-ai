# Guardrail의 정책 판정과 분류 모델

[Guardrails 목차](README.md) · [Decision](../decision/README.md)

<br>

## 분류 점수와 정책의 책임

Guardrail(가드레일)은 요청, 출력, 도구 호출 등이 서비스 정책을 따르도록 제어하는 시스템 경계다. 분류 모델은 특정 위험 범주의 점수를 추정할 수 있지만 모델의 출력이 곧 집행 정책인 것은 아니다.

~~~mermaid
flowchart LR
 X["Input / output / tool request"] --> D["Detector"]
 D --> S["Scores and evidence"]
 S --> P["Policy decision"]
 P --> A["Allow"]
 P --> B["Deny"]
 P --> H["Review"]
~~~

정규표현식은 일정 패턴의 존재를 저렴하게 판단할 수 있고 의미 분류는 문맥 정보를 반영할 수 있다. 서로 대체하는 방식보다 어느 단계에서 누락과 오경보가 발생하는지 분리한다. 중요한 보안 결정은 도구의 권한, 데이터 접근 제어, 서버 측 정책에 의존해야 한다.

<br>

## 임계값은 왜 필요한가

모델 score가 실제 위험 probability p로 적절히 보정되었다고 가정하자. 위험을 허용하는 비용 C_FN과 정상 요청을 차단하는 비용 C_FP가 있다. 허용 기대비용 pC_FN과 차단 기대비용 (1-p)C_FP를 비교하면 차단이 더 유리한 조건은

~~~math
p>\frac{C_{FP}}{C_{FP}+C_{FN}}
~~~

이다. 예를 들어 C_FN=9, C_FP=1이면 threshold는 0.1이다. 이는 단순 비용 모형의 결과이며 실제 정책에 그대로 적용할 수 있다는 의미는 아니다. 정책의 법적 요구, 다중 범주, 검토 단계, 보정 오차 및 분포 변화를 고려한다.

<br>

## 운영상 비용

큰 입력을 모든 detector에 보내면 지연과 비용이 커진다. Cascade의 1차 검사에 들어갈 대상과 2차 검사의 목적을 정하고, 각 단계의 recall과 latency를 측정한다. 전체 요청에 대한 fail-open/fail-closed 및 timeout 정책은 서비스 위험을 고려해 결정한다. 민감한 요청 원문을 일반 로그에 그대로 보존할 필요는 없다.

원전: [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails), [OWASP GenAI Security](https://genai.owasp.org/). [확률과 base rate](../mathematics/06-probability-from-events.md).
