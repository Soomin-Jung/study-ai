# 전기 신호에서 대역폭까지

[목차](README.md)

<br>

## 비트는 물리적으로 무엇인가

bit는 두 상태를 구별하는 정보의 단위다. 금속 배선의 전압·전류 또는 광섬유의 광신호 등 물리량에 정보를 부호화한다. 고속 전기 링크에서 차동 신호는 두 도체 사이 전압 차이를 이용한다. 실제 신호는 이상적인 사각파가 아니다. 송신기, PCB trace, connector, cable, 수신기의 impedance(임피던스)와 주파수 응답 때문에 왜곡된다. 전자가 케이블 처음부터 끝까지 같은 속도로 달려가는 그림보다 전자기장의 전파로 이해하는 편이 정확하다.

회로의 capacitance(정전용량)와 inductance(인덕턴스), 저항 및 손실 때문에 고주파 성분이 감쇠하고 서로 다른 symbol이 간섭할 수 있다. Transmission Line(전송선)에서 특성 임피던스 Z0와 부하 ZL가 다르면 반사가 발생한다.

~~~math
\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}
~~~

Gamma는 전압 반사계수다. 단순 저항성 100Ω 전송선과 120Ω 종단이면 약 0.091이다. 실제 차동 channel은 주파수별 복소 임피던스와 S-parameter로 분석하며 이 식은 단일 불연속점의 예다.

<br>

## SerDes와 symbol

SerDes(Serializer/Deserializer, 직렬화·역직렬화 회로)는 내부 병렬 데이터를 고속 serial symbol로 보내고 수신한 symbol에서 데이터를 복원한다. CDR(Clock and Data Recovery, 클록 및 데이터 복구)은 수신 타이밍을 복원한다. Equalization(등화)은 channel 손실과 symbol 간 간섭을 보상한다. Retimer(리타이머)는 신호를 복구해 다시 송신하고 redriver는 신호 품질을 보상하는 별도 장치다.

![NRZ와 PAM4의 이상화된 신호](assets/nrz-pam4.svg)

NRZ(Non-Return-to-Zero, 비복귀 영점)는 두 수준으로 1bit/symbol, PAM4(Pulse Amplitude Modulation 4-level, 4레벨 펄스 진폭 변조)는 네 수준으로 2bit/symbol을 표현한다. PAM4는 동일 symbol rate에서 raw bits를 두 배로 늘릴 수 있지만 수준 간 여유가 줄어 오류 관리가 중요하다. 실제 전기 신호의 눈 모양(eye diagram)은 진폭과 타이밍 여유를 분석하는 도구다.

<br>

## 대역폭은 왜 물리적 제약인가

물리학의 bandwidth는 주파수 범위(Hz)를 의미한다. 컴퓨터 시스템에서는 흔히 단위 시간에 전송할 수 있는 정보량(bit/s, byte/s)을 bandwidth라 부른다. 둘은 동일 단위가 아니지만 channel의 주파수 응답, noise와 modulation이 가능한 정보량을 제한한다.

N lanes, symbol rate R_s, symbol당 log2(M) bits, coding 효율 η의 단순 raw-to-coded 모델은

~~~math
B_{\rm coded}=\frac{N R_s\log_2 M\eta}{8}\quad\mathrm{bytes/s}
~~~

이다. packet header, CRC, FEC, idle, credit, retry, scheduling 등은 별도 overhead다. PCIe 표기의 GT/s는 해당 규격이 정의하는 transfer rate이므로 PAM4의 symbol 수로 다시 곱하면 안 된다.

BER(Bit Error Rate, 비트 오류율)은 오류 bit 수/관측 bit 수의 추정값이다. 400 Gbit/s의 raw stream에 BER=10^-12를 단순 가정하면 기대 raw 오류는 0.4 bit/s다. 실제 오류가 burst인지, FEC 전인지 후인지에 따라 해석이 다르다. FEC(Forward Error Correction, 순방향 오류 정정)는 여분의 정보를 사용해 제한된 오류를 복원한다. CRC(Cyclic Redundancy Check, 순환 중복 검사)는 오류 검출에 사용된다. 정정된 오류가 있다고 곧바로 application 데이터 손실이 발생한 것은 아니다.

<br>

## 케이블 길이와 홉은 서로 다른 지연이다

propagation delay(전파 지연)는 길이/전파 속도다. 예를 들어 광섬유에서 2×10^8 m/s를 가정하면 100m는 약 0.5μs다. serialization delay(직렬화 지연)는 payload 크기/전송률이며 4KiB를 50 GB/s에서 보내면 약 82ns다. switch pipeline, PHY, FEC, queue, protocol 왕복 지연은 별도다. 눈에 보이는 케이블 길이만으로 latency를 설명할 수 없다.

공식: [PCI-SIG PAM4](https://pcisig.com/why-does-pcie-60-specification-utilize-pam4-signaling-over-nrz-signaling), [PCIe FEC](https://pcisig.com/what-forward-error-correction-fec-and-how-it-utilized-pcie-60-specification), [NVIDIA cable definitions](https://networking-docs.nvidia.com/cablemanagfaq/cable-and-connector-definitions), [physical-link triage](https://networking-docs.nvidia.com/connnectxtriageguide/physical-link-cable-optic-fec-and-ber).
