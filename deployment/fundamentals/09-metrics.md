# 메트릭 사전: 서비스에서 GPU까지

[개론](README.md) · [관측 심화](../optimization/07-observability-and-experiment-design.md) · [GPU 지표](../../hardware/gpu/06-metrics-and-observability.md)

메트릭은 병목의 증거 중 하나이지 원인 그 자체가 아니다. 단위, 집계 대상, 시간 구간, 계측 경계를 알아야 의미를 해석할 수 있다. 아래 이름은 2026-12-16 공개 vLLM 및 NVIDIA DCGM 문서의 예시다. 정확한 이름, label, enabled 여부는 설치 버전의 /metrics 및 exporter config를 우선한다.

<br>

## 요청과 토큰 지표

Time to First Token(첫 토큰까지의 시간, TTFT)은 요청 시작부터 첫 토큰까지의 시간이다. Inter-Token Latency(토큰 간 지연, ITL)는 연속 출력 사이의 간격이다. Time per Output Token(출력 토큰당 시간, TPOT)은 요청당 평균 생성 간격이며 일반적인 client 측 계산은 (E2E-TTFT)/(O-1), O>1이다. 스트림 chunk가 여러 token을 포함하는 경우 token timestamp를 어떻게 정의했는지 확인한다. Engine 측 phase metric과 client 측 네트워크·proxy 포함 latency는 다르다.

![요청의 측정 경계](assets/request-timeline.svg)

| Metric | 종류 / 단위 | 의미 |
|---|---|---|
| vllm:time_to_first_token_seconds | histogram / s | 엔진 측 TTFT |
| vllm:inter_token_latency_seconds | histogram / s | 출력 사이의 지연 |
| vllm:request_time_per_output_token_seconds | histogram / s | 요청별 TPOT |
| vllm:e2e_request_latency_seconds | histogram / s | 요청 전체 지연 |
| vllm:request_queue_time_seconds | histogram / s | WAITING 시간 |
| vllm:request_prefill_time_seconds | histogram / s | PREFILL phase 시간 |
| vllm:request_decode_time_seconds | histogram / s | DECODE phase 시간 |
| vllm:prompt_tokens_total | counter / tokens | prompt tokens |
| vllm:generation_tokens_total | counter / tokens | 생성 tokens |
| vllm:num_requests_running | gauge / requests | 실행 중 |
| vllm:num_requests_waiting | gauge / requests | 대기 중 |
| vllm:kv_cache_usage_perc | gauge / fraction | 사용 중인 KV block 비율 |
| vllm:iteration_tokens_total | histogram / tokens | iteration에 처리된 토큰 수 |

Prometheus counter는 exporter에 따라 _total suffix로 노출된다. 문서의 counter base name과 실제 exposition을 대조한다. cached input token과 신규 계산 token을 분리해야 prompt tok/s를 물리 연산량으로 오해하지 않는다.

<br>

## Cache, SD와 전송 지표

| 지표 계열 | 해석 |
|---|---|
| prefix_cache_hits / prefix_cache_queries | queried token 대비 cache hit; 요청 비율 아님 |
| external_prefix_cache_hits / queries | 외부 connector의 cache 재사용 |
| request_prefill_kv_computed_tokens | 실제 새로 계산한 prefill KV token |
| request_num_preemptions | 요청별 preemption 수 분포 |
| spec_decode_num_drafts / draft_tokens / accepted_tokens | draft round와 후보·수락 수; 버전별 실제 이름 확인 |
| spec_decode_num_accepted_tokens_per_pos / verified_tokens_per_pos | 위치별 수락·검증 수 |
| nixl_xfer_time_seconds / bytes_transferred | KV 전송 시간/bytes 분포 |
| nixl_num_failed_transfers / num_kv_expired_reqs | 실패 및 lease expiry |
| kv_block_lifetime_seconds / reuse_gap_seconds | 옵션 활성 시 cache residency 분포 |

SD의 mean acceptance length가 accepted/draft rounds인지 bonus를 포함하는지 명시한다. NIXL 전송 latency는 전체 handoff 및 queue latency가 아니다. EPLB의 rank별 부하와 collective 시간은 버전에 따라 별도 telemetry/log/trace가 필요하며 보편적 Prometheus 이름을 가정하지 않는다.

<br>

## GPU와 통신: NVIDIA DCGM

Data Center GPU Manager(데이터센터 GPU 관리자, DCGM)의 device-level 관측은 개별 프로세스 attribution을 보장하지 않는다.

| 대표 exporter field | 의미 / 단위 주의 |
|---|---|
| DCGM_FI_DEV_GPU_UTIL | 장치 busy 비율, 보통 % |
| DCGM_FI_DEV_FB_USED | framebuffer 사용량, 보통 MiB |
| DCGM_FI_PROF_SM_ACTIVE | Streaming Multiprocessor 활성 비율 |
| DCGM_FI_PROF_SM_OCCUPANCY | 활성 warp occupancy 관련 비율 |
| DCGM_FI_PROF_PIPE_TENSOR_ACTIVE | tensor pipe 활성 비율 |
| DCGM_FI_PROF_DRAM_ACTIVE | device memory activity 비율 |
| DCGM_FI_PROF_PCIE_TX_BYTES / RX_BYTES | exporter 정의에 따른 PCIe traffic |
| DCGM_FI_PROF_NVLINK_TX_BYTES / RX_BYTES | exporter 정의에 따른 NVLink traffic |
| DCGM_FI_DEV_POWER_USAGE | 전력 W |
| DCGM_FI_DEV_SM_CLOCK | clock MHz |
| DCGM_FI_DEV_XID_ERRORS | GPU 오류 상태 |

PROF 계열의 activity와 bandwidth bytes/s를 혼동하지 않는다. profiling field는 호환 가능한 counter group과 multiplexing 제약이 있다. 이름이 bytes로 끝나도 counter인지 rate gauge인지 HELP/TYPE, DCGM 문서에서 확인 후 rate 적용 여부를 결정한다.

<br>

## PromQL: 평균과 percentile을 구분하기

아래는 실제 metric이 존재할 때 사용하는 예다. model_name label 존재 여부를 확인하고 scrape job 및 replica scope를 명시한다.

~~~promql
sum by (model_name) (rate(vllm:generation_tokens_total[5m]))
~~~

~~~promql
histogram_quantile(0.95,
  sum by (model_name, le) (
    rate(vllm:time_to_first_token_seconds_bucket[5m])
  )
)
~~~

~~~promql
sum(rate(vllm:request_queue_time_seconds_sum[5m]))
/
sum(rate(vllm:request_queue_time_seconds_count[5m]))
~~~

rate(counter)는 초당 증가율이다. histogram의 평균은 sum 증가율/count 증가율이다. percentile은 bucket 분포에서 추정한다. replica별 p95 평균은 전체 요청 p95가 아니며 서로 다른 phase의 p95를 더해 E2E p95로 사용할 수 없다. histogram bucket 경계, reset, scrape interval과 샘플 수를 확인한다.

hit ratio는 sum(rate(hits))/sum(rate(queries))로 계산하며 분모 0이면 의미 있는 관측값이 없다. 임의로 0%라고 표시하지 않는다. SD acceptance 역시 같은 집계 범위에서 token/round 또는 verified/accepted 분모를 선택한다.

공식: [vLLM production metrics](https://docs.vllm.ai/en/latest/usage/metrics/), [metrics design](https://docs.vllm.ai/en/latest/design/metrics/), [DCGM profiling](https://docs.nvidia.com/datacenter/dcgm/latest/learn/modules/profiling.html), [DCGM exporter metrics](https://docs.nvidia.com/datacenter/dcgm/latest/reference/dcgm-exporter-metrics.html), [Prometheus histogram](https://prometheus.io/docs/practices/histograms/).
