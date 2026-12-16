# 역삼각함수와 각도 복원

[수학 목차](../README.md) · [단원 목차](README.md)

## 왜 정의역을 제한하는가

sin θ=1/2를 만족하는 각은 π/6, 5π/6, 그리고 2π의 정수배를 더한 수들이다. 따라서 sin 전체의 역함수는 없다. arcsin은 입력을 [-1,1], 출력 각도를 [-π/2,π/2]로 제한해 역함수를 만든다. arccos의 출력은 [0,π], arctan의 출력은 (-π/2,π/2)다.

![arcsin 그래프](../assets/atlas-arcsin.svg)

![arccos 그래프](../assets/atlas-arccos.svg)

![arctan 그래프](../assets/atlas-arctan.svg)

예: arcsin(1/2)=π/6, arccos(1/2)=π/3, arctan(1)=π/4이다. sin⁻¹ x라는 표기는 보통 arcsin을 뜻하고 1/sin x(역수)와는 다르다.

<br>

## atan2와 벡터 방향

(y/x)의 arctan만 구하면 (x,y)=(1,1)과 (-1,-1)을 구분할 수 없다. 둘의 비율이 모두 1이기 때문이다. atan2(y,x)는 두 좌표의 부호를 모두 사용하여 사분면을 반영한 각을 계산한다. 일반적인 결과 범위는 -π에서 π 부근이며 끝점 관례는 구현에 따른다. 원점의 방향은 수학적으로 정해지지 않는다.

<br>

## 각도를 구하는 응용

영벡터가 아닌 a,b에 대해 θ=arccos((a·b)/(|a||b|))로 두 벡터 사이 0~π의 각을 구한다. 코사인 유사도는 각도 자체가 아닌 그 코사인이다. 부동소수점 때문에 계산된 비율이 1을 조금 넘을 수 있어 arccos 전에 [-1,1]로 clamp하는 구현이 있다. 이는 수치 오차 처리이지 영벡터의 정의를 해결하는 것은 아니다.

[벡터 내적](../linear-algebra/06-vector-operations.md).

<br>

<!-- lesson-nav:start -->
[이전: 진폭, 주기, 위상과 파형 변형](03-amplitude-frequency-phase.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
