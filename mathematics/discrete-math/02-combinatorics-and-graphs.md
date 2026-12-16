# 조합, 그래프와 경로의 비용

[수학 목차](../README.md) · [단원 목차](README.md)

## 순서와 중복

서로 다른 4개 중 2개를 순서 있게 고르면 4×3=12개다. 순서 없이 고르면 각 묶음이 2번씩 세어져 6개다. 중복 허용 여부에 따라 경우의 수가 달라진다. [경우의 수](../probability-statistics/00-counting-and-events.md).

<br>

## 그래프란 무엇인가

그래프 G=(V,E)의 V는 정점(vertex), E는 간선(edge)이다. 함수 그래프와 이름은 같지만 다른 개념이다. 간선에 방향이 있으면 유향 그래프, 없으면 무향 그래프다. 가중치는 비용, 거리 또는 용량을 나타낼 수 있다.

~~~mermaid
flowchart LR
 A ---|2| B
 B ---|3| D
 A ---|1| C
 C ---|8| D
~~~

A→B→D는 두 간선, 가중치 합 5다. A→C→D도 두 간선이지만 비용은 9다. 홉 수와 경로 비용은 다르다. 물리 링크의 capacity는 비용 합과 달리 직렬 경로의 최소 capacity가 상한이며 공유 링크를 함께 고려한다.

<br>

## 트리와 DAG

트리는 연결된 무향 그래프 중 cycle이 없는 구조다. n개 정점이면 n-1개 간선을 갖는다. DAG(Directed Acyclic Graph, 방향 비순환 그래프)는 방향 있는 순환이 없는 그래프다. 연산 그래프에서 입력 의존성이 먼저 계산되도록 위상정렬할 수 있다. 실제 반복 모델은 시간 단계를 펼쳐 DAG로 표현할 수 있다.

[하드웨어 경로의 병목](../../hardware/interconnect/04-topology-and-bottlenecks.md).

<br>

<!-- lesson-nav:start -->
[이전: 명제, 논리, 집합과 증명](01-logic-and-sets.md) · [상위 목차](README.md)
<!-- lesson-nav:end -->
