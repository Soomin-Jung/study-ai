# DistServe (2024)

Zhong et al. · [OSDI 원전](https://www.usenix.org/conference/osdi24/presentation/zhong-yinmin) · [arXiv](https://arxiv.org/abs/2401.09670)

검토 범위: 공개 초록 및 핵심 아이디어의 독립 해설. 논문 전체의 실험 재현은 아님.

<br>

## 문제와 해법

Prefill과 decode가 GPU를 공유하면 두 단계의 자원 배치가 결합되고 큰 입력이 decode 지연에 영향을 줄 수 있다. DistServe는 두 단계의 GPU를 분리하여 단계별 parallelism과 자원 배치를 결정한다.

~~~mermaid
flowchart LR
 R[Router] --> P[Prefill GPUs]
 P --> K[KV transfer]
 K --> D[Decode GPUs]
 D --> U[Client token stream]
~~~

TTFT(Time to First Token, 첫 토큰까지의 시간)와 TPOT(Time per Output Token, 출력 토큰당 시간)의 SLO를 함께 충족하는 요청률에 초점을 둔다. 6 GiB의 KV를 50 GB/s의 유효 대역폭으로 옮기면 이상적인 전송 하한은 약 0.129초다. 분리로 절약하는 간섭 비용이 이 전송과 추가 queue의 비용보다 커야 한다.

논문에서 보고한 개선 수치는 해당 실험 조건의 결과다. [분산 추론](../deployment/parallelism-and-kv.md) · [KV 전송](../deployment/kv-transfer-and-offload.md).
