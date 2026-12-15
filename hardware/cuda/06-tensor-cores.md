# Tensor Core와 수치 형식

[목차](README.md) · [수치 정밀도](../gpu/05-numerical-precision-and-tensor-cores.md)

<br>

## 곱셈과 덧셈을 묶는 이유

행렬곱은 곱한 값의 합을 반복한다. Fused Multiply-Add(융합 곱셈-덧셈, FMA)는 a×b+c를 하나의 연산으로 처리한다. NVIDIA Tensor Core는 지원되는 작은 행렬 tile의 multiply-accumulate를 고효율로 수행하는 특수 연산 장치다. 개별 thread가 독립적으로 scalar FMA를 수행하는 방식과 실행·데이터 배치가 다르다.

FP32, FP16, BF16, FP8, FP4, INT8 등은 수 표현 방식이며 Tensor Core의 지원 여부와 처리량은 GPU 세대 및 instruction/accumulator 설정에 따라 달라진다. 저장 dtype과 multiply dtype, accumulation dtype을 구분해야 한다.

<br>

## 왜 낮은 비트 정밀도를 쓰는가

weight를 2 bytes에서 1 byte로 줄이면 이상적으로 읽는 데이터량이 절반이 된다. 동일 bandwidth에서 weight 이동이 병목일 때 유리하다. 그러나 scale과 metadata, 다른 dtype tensor, dequantization, kernel 지원, 정확도 하락은 별도다. 특정 GPU의 peak FP8 FLOP/s를 BF16이나 모든 quantization 형식에 그대로 적용하지 않는다.

<br>

## 연산량과 실제 속도

2MKN FLOPs라는 모델 연산량이 같아도 kernel이 어떤 instruction을 사용하는지, tile 정렬이 맞는지, 데이터가 어느 memory tier에서 공급되는지에 따라 속도가 다르다. [GEMM tiling](05-gemm-tiling.md)과 [profiling](09-profiling.md)에서 이를 연결한다.

원전: [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/), [CUTLASS](https://github.com/NVIDIA/cutlass).
