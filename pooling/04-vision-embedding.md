# 04. Vision embedding과 이미지-언어 정렬

[목차](README.md) · [VLM](../vlm/README.md) · [Bi-encoder](02-bi-encoder.md)

이미지는 H×W×C 픽셀 텐서다. ViT는 patch embedding으로 위치별 token representation을 생성한다. 이미지 검색에는 CLS, mean, attention pooling 또는 multi-vector representation으로 변환할 수 있다. Vision embedding이 반드시 언어 embedding과 호환되는 것은 아니다. 두 공간을 비교하려면 정렬 학습이 필요하다.

CLIP은 이미지 encoder f(I), 텍스트 encoder g(T)를 별도로 훈련하여 대응 이미지-텍스트가 높은 similarity를 갖도록 학습한다. 정규화된 이미지/텍스트 벡터와 학습 가능한 양의 logit scale α로 B×B 점수 행렬을 계산한다.

~~~math
S_{ij}=\alpha\,\frac{f(I_i)^Tg(T_j)}{\|f(I_i)\|\|g(T_j)\|},\quad
L=\frac{CE(S,i)+CE(S^T,i)}{2}
~~~

CE는 배치 평균이며 두 방향을 학습하는 이유는 image→text와 text→image 모두 올바른 상대를 찾게 하기 위해서다. 이미지 검색과 zero-shot 분류는 동일한 공간을 활용할 수 있다. 하지만 이미지의 세부 위치나 문서 레이아웃이 단일 벡터에 보존된다는 보장은 없다.

SigLIP은 정답/오답 쌍에 sigmoid 기반 pairwise objective를 적용한다. y_ij∈{-1,+1}, z_ij=scale×similarity+bias라 하면 한 쌍의 loss는 log(1+exp(-y_ij z_ij))이다. CLIP식 softmax는 행/열의 다른 후보 점수와 결합되고 SigLIP식 pair loss는 각 쌍에 직접 적용된다. 실제 구현은 배치 구성, 정규화, 분산 학습 통신 방식에 따라 차이가 있다.

원전: [CLIP (2021)](https://proceedings.mlr.press/v139/radford21a.html), [SigLIP (2023)](https://arxiv.org/abs/2303.15343).

확인 과제: 이미지와 텍스트 encoder 출력 차원이 같은 것만으로 왜 cosine이 의미를 갖지 않는가? 생성형 VLM에서 LLM에 들어가는 visual token과 검색용 image embedding의 목적은 어떻게 다른가?
