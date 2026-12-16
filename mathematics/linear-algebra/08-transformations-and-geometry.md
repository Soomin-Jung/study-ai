# 선형변환의 기하학적 의미

[수학 목차](../README.md) · [행렬곱](02-matrix-as-map.md)

<br>

## 행렬의 열은 기저벡터의 이동 결과다

A=[[a,b],[c,d]]를 열벡터 (1,0), (0,1)에 곱하면 각각 (a,c), (b,d)이다. 단위 정사각형의 두 변이 어떻게 변하는지 알면 모든 점의 변환을 계산할 수 있다. x=(x₁,x₂)이면 Ax=x₁ A e₁+x₂ A e₂다.

<br>

## 확대와 축소

![한 축은 확대하고 다른 축은 축소](../assets/atlas-matrix-scale.svg)

A=diag(2,0.5)는 가로 길이를 두 배, 세로를 절반으로 한다. 단위 정사각형은 면적 1인 직사각형이 된다. 행렬식은 2×0.5=1이다. 길이와 면적을 구분한다.

<br>

## 회전과 전단

![45도 회전](../assets/atlas-matrix-rotate.svg)

R=[[cosθ,-sinθ],[sinθ,cosθ]]는 길이와 각도를 유지한다. RᵀR=I이고 det R=1이다. θ=π/4이면 e₁은 (√2/2,√2/2)로 이동한다.

![전단 변환](../assets/atlas-matrix-shear.svg)

A=[[1,1],[0,1]]은 x'=x+y, y'=y인 전단(shear)이다. 면적은 1로 유지되지만 각도와 길이는 일반적으로 변한다. determinant만으로 모든 기하학적 성질을 결정할 수 없는 이유다.

<br>

## 투영과 랭크 감소

![x축으로 투영](../assets/atlas-matrix-project.svg)

A=[[1,0],[0,0]]은 (x,y)를 (x,0)으로 보낸다. 평면의 모든 점이 직선 위로 이동한다. 서로 다른 입력 (1,0),(1,2)가 같은 결과 (1,0)이므로 역행렬이 없다. det=0, rank=1이다. rank 감소가 정보를 잃을 수 있다는 뜻을 기하학적으로 볼 수 있다.

[기저와 역행렬](04-basis-and-inverse.md) · [SVD](05-svd-and-pca.md).

<br>

<!-- lesson-nav:start -->
[이전: SVD와 PCA](05-svd-and-pca.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
