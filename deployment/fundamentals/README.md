# 배포 최적화

[배포 목차](../README.md) · [수학](../../mathematics/README.md) · [GPU](../../hardware/README.md) · [추론 엔진](../../inference/README.md)

Inference Serving Optimization(추론 서빙 최적화)은 모델 품질을 허용 범위 내에서 유지하면서 제한된 연산, 메모리, 네트워크 자원으로 서비스 목표를 충족시키는 설계 문제다.

<br>

## 읽는 순서

| 장 | 내용 |
|---|---|
| [하드웨어 통신](../../hardware/interconnect/README.md) | 전기 신호, PCIe, BIOS, HCA, IB switch, GDRDMA |
| [00. 컴퓨터 시스템과 OS](../../systems/README.md) | CPU ISA, NUMA, PCIe/NVLink, Linux, cgroup, 드라이버 |
| [01. 모델과 자원 회계](01-resource-accounting.md) | 활성 parameter, FLOPs, roofline, prefill/decode |
| [02. 수치 표현과 양자화](02-model-precision.md) | FP32/BF16/FP16/FP8/FP4/INT, W/A/accumulator, scale |
| [03. KV cache와 상태](03-kv-state.md) | GQA/MLA/recurrent, dtype, block, capacity |
| [04. 분산 배포](04-parallelism.md) | TP/PP/DP/EP/PCP/DCP, process group과 통신 |
| [05. EP와 EPLB](05-expert-parallelism.md) | MoE routing, dispatch/combine, redundancy |
| [06. 스케줄러와 token budget](06-scheduler.md) | MBT/MNS, admission, chunked prefill, SD |
| [07. 실행 최적화](07-execution.md) | CUDA Graph, fusion, compilation, SD, DBO |
| [08. 분리 배포와 cache](08-disaggregation.md) | PDD, NIXL/Mooncake, prefix, offload |
| [09. 메트릭과 계측](09-metrics.md) | vLLM, DCGM, PromQL |
| [10. 병목 진단](10-diagnosis.md) | latency, throughput, queue, rank skew |
| [11. 용량·비용·실험](11-capacity-and-experiments.md) | SLO goodput, GPU-hour, 부하 곡선 |
| [12. 설정 상호작용](12-design-patterns.md) | dense, MoE, long context, hybrid, pooling, VLM |
| [13. 원전 지도](13-paper-lineage.md) | 논문과 해결하려는 문제 |

<br>

## 전체 시스템의 인과관계

~~~mermaid
flowchart TD
 W["Workload: length, arrival, reuse, SLO"] --> M["Model: layer shape, active parameters"]
 M --> Q["Precision and quantization"]
 M --> S["State: KV / recurrent / encoder"]
 Q --> H["GPU memory and compute"]
 S --> H
 S0["Host: CPU, NUMA, OS and fabric"] --> P
 H --> P["TP / PP / DP / EP / CP placement"]
 P --> C["Collectives and transfers"]
 W --> B["Scheduler: tokens, sequences, admission"]
 S --> B
 C --> K["Kernel and graph execution"]
 B --> K
 K --> O["TTFT / ITL / throughput / cost"]
 O -. "Measure, revise hypothesis" .-> P
 O -.-> B
~~~

모델과 workload가 입력이며, latency·goodput·정확도·비용이 결과다. 설정은 하나 이상의 자원 제약을 바꾼다. 개념은 엔진 독립적으로 설명하고 설정·지표는 2026-12-16 공개 vLLM 문서를 참고한다. 실제 tag, checkpoint, GPU, backend 및 /metrics에서 확인해야 한다.

[기존 심화 교재](../optimization/README.md) · [Attention](../../llm/attention/README.md) · [SD 논문 계보](../../inference/speculative-decoding/10-paper-map.md).
