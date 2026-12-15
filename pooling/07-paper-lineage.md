# 07. 논문 계보: 검색과 표현 학습

[목차](README.md)

| 원전 | 이전 제약 | 제안과 후속 의미 |
|---|---|---|
| [Passage Re-ranking with BERT, 2019](https://arxiv.org/abs/1901.04085) | lexical match만으로 의미 관계 포착 어려움 | pair joint scoring, 후보 reranking |
| [Sentence-BERT, 2019](https://aclanthology.org/D19-1410/) | 모든 문장쌍 joint inference | Siamese/triplet 구조로 고정 벡터 검색 |
| [DPR, 2020](https://arxiv.org/abs/2004.04906) | open-domain QA에서 lexical 후보 의존 | 질문·passage dual encoder와 dense retrieval |
| [ColBERT, 2020](https://arxiv.org/abs/2004.12832) | 한 벡터에 압축하며 token 신호 손실 | 독립 token 표현 + late interaction |
| [CLIP, 2021](https://proceedings.mlr.press/v139/radford21a.html) | 고정 class supervision | 자연어-이미지 대응을 학습하여 shared space |
| [SigLIP, 2023](https://arxiv.org/abs/2303.15343) | softmax의 batch 내 상대 정규화 | pairwise sigmoid objective |

계보는 직접적인 인용 관계를 모두 주장하는 것이 아니다. 각 논문의 문제·방법과 비교할 기술적 축을 보여준다. SBERT/DPR/ColBERT는 검색 표현의 granularity 및 상호작용 비용, CLIP/SigLIP은 multimodal alignment objective의 차이에 초점을 둔다. 전체 원문 수식·실험을 재현한 리뷰가 아니라 첫 읽기용 원전 지도다.

심화 연구 항목: sparse+dense hybrid, multilingual retrieval, instruction-conditioned embeddings, multi-vector visual document retrieval, hard negative mining, distillation, dimension-adaptive embeddings, vector quantization, generative retrieval. 개별 논문·checkpoint 검증 후 정본에 추가한다.
