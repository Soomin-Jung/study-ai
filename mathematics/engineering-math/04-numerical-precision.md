# 수치해석과 부동소수점 오차

[수학 목차](../README.md)

<br>

## 실수 계산과 컴퓨터 계산

유한 비트에는 유한 개의 표현만 존재한다. 0.1은 이진법에서 무한 반복 소수라 일반 binary floating point로 정확히 저장되지 않는다. 정규화된 binary floating point는 부호, 지수, 유효숫자로 값의 크기를 표현한다. 지수가 커지면 인접 표현값 사이 절대 간격도 커진다.

Unit in the Last Place(마지막 자리 단위, ULP)는 표현값 사이의 간격을 설명하는 척도다. 1 근처에서 FP32의 다음 큰 수는 1+2^-23이다. 최근접 반올림의 unit roundoff는 2^-24다(정상수, overflow/underflow 제외). machine epsilon이라는 이름은 문헌마다 어느 값을 지칭하는지 확인한다.

<br>

## 덧셈의 순서가 왜 결과를 바꾸나

실수에서는 (a+b)+c=a+(b+c)다. FP32에서 a=10^8, b=-10^8, c=1이면 (a+b)+c=1인데 a+(b+c)는 b+c가 b로 반올림되어 0이 될 수 있다. 병렬 reduction이 다른 순서로 계산하면 bitwise 결과가 달라질 수 있다.

~~~python
import struct
def f32(x):
    return struct.unpack("f", struct.pack("f", x))[0]
a,b,c=map(f32, [1e8,-1e8,1])
print(f32(f32(a+b)+c), f32(a+f32(b+c)))  # 1.0, 0.0
~~~

Overflow는 최대 유한 표현 범위를 넘는 현상, underflow는 매우 작은 값에서 subnormal 또는 0으로 가는 현상이다. Cancellation(상쇄)은 가까운 값의 차를 구할 때 이미 존재하던 오차가 상대적으로 크게 나타날 수 있는 현상이다.

<br>

## 조건수와 알고리즘 안정성

가역 A의 2-norm 조건수 κ₂(A)=σ_max/σ_min이다. diag(1,0.001)은 κ₂=1000이다. y=Ax의 역문제에서 작은 두 번째 방향 오차가 1000배 증폭될 수 있다. 이는 문제의 민감도다. 수치적으로 안정적인 알고리즘도 본래 ill-conditioned 문제의 민감도를 없애지 못한다.

Log-sum-exp에서 최대값을 빼는 방법, variance의 안정적인 누적, 높은 정밀도의 accumulation은 연산 오차를 줄이는 예다. 양자화는 표현을 의도적으로 제한하는 별도 과정이다. FP8 weight라고 accumulator까지 FP8이라고 단정하지 않는다.

공식: [PyTorch numerical accuracy](https://docs.pytorch.org/docs/stable/notes/numerical_accuracy.html) · [모델 dtype](../../deployment/fundamentals/02-model-precision.md).

<br>

<!-- lesson-nav:start -->
[이전: 미분방정식](03-differential-equations.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
