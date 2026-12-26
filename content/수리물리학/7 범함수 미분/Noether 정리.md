---
title: "Noether 정리"
tags:
  - 수리물리학/범함수
---

> [!abstract] 요지
> Noether 정리(Noether's theorem)는 $L$이 어떤 연속 변환에 대해 변하지 않으면(대칭), 그 변환에 대응하는 양이 시간에 따라 보존된다는 정리이다. 좌표 $q^j$가 $L$에 나타나지 않으면 그 정준 운동량 $\partial L/\partial\dot q^j$가 보존된다.

$$
\frac{\partial L}{\partial q^j}=0\quad\Longrightarrow\quad\frac{d}{dt}\Pi_j=0,\qquad\Pi_j=\frac{\partial L}{\partial\dot q^j}
$$

- **언제 꺼내나**: 운동방정식을 다 풀기 전에 보존량부터 찾을 때 Noether 정리를 쓴다. 보존량을 하나 찾을 때마다 풀어야 할 식이 하나씩 줄어든다.
- **쓰는 순서**:
  1. $L$을 일반화 좌표로 적는다.
  2. $L$에 빠져 있는 좌표(순환 좌표)나 $t$를 찾는다.
  3. 빠진 좌표의 정준 운동량, 또는 $t$가 빠졌으면 $H$를 상수로 둔다.
- **세 가지 대칭**:
  1. $L$이 시간 이동 $t\to t+\delta t$에 대해 변하지 않으면 에너지 $H$가 보존된다.
  2. $L$이 공간 이동 $x^a\to x^a+\delta x^a$에 대해 변하지 않으면 운동량 $p_a=m\dot x^a$가 보존된다.
  3. $L$이 회전 $\phi\to\phi+\delta\phi$에 대해 변하지 않으면 각운동량 $L_z=m\rho^2\dot\phi$가 보존된다.
- **왜 되나**: $\partial L/\partial q^j=0$을 Euler–Lagrange 방정식에 넣으면 $\frac{d}{dt}\frac{\partial L}{\partial\dot q^j}=0$만 남는다.
- **좌표를 잘 골라야 보인다**: 중심력 문제의 $L$을 Cartesian 좌표로 쓰면 $x$와 $y$가 모두 $L$에 들어 있어 대칭이 드러나지 않는다. $L$을 극좌표로 쓰면 $\phi$가 빠지므로 각운동량 보존이 바로 보인다.
- **검산**: 보존된다는 양을 시간으로 미분해 운동방정식을 쓰면 0이 나오는지 본다.
- **다른 과목에서**: 양자역학에서는 대칭을 나타내는 연산자가 $H$와 교환하면 그 양이 보존된다. 구대칭 퍼텐셜에서 $L^2$, $L_z$가 $H$와 교환해 상태에 양자수 $l$, $m$이 붙는 것이 그 예이다([[교환하면 고유벡터를 공유한다]]). 양자역학 쪽 증명은 이 수업에서 다루지 않았다.

## 생각 흐름

> [!quote] 내 필기에서 (수리물리2 67쪽, 강의자료 여백)
> \* $L[t]=L[t+\Delta t]$ → energy conservation
> $L[x]=L[x+\Delta x]$ → momentum conservation
> $L[\phi]=L[\phi+\Delta\phi]$ → angular moment conservation
>
> ![[mp2_p67_symmetry.jpg]]

**지금 정리**: 세 가지 대칭이 세 가지 보존량과 하나씩 짝을 이룬다. (필기의 angular moment는 angular momentum이다.)

2학기 문제집 3-3은 원뿔면 위에서 줄로 이어진 두 물체의 운동을 다룬다.

> [!quote] 내 풀이에서 (2학기 문제집 3-3, 수리물리2 88쪽)
> → $t$는 '묵시적 변수', $L$에 $\phi$는 독립변수이지만 식에 이에 관련된 항이 없는 것으로 보아 해당 운동에서 각운동량이 보존되는 것을 알 수 있다 → \* $\frac{\partial L}{\partial\phi}=0$ 인게 보존이랑 무슨 상관...?
> 이는 (d)와 관련된 문제이기도 한데,
> $L(q_i,\dot q_i,t)$에 대해
> $$
> P_i=\frac{\partial L}{\partial q_i}=0
> $$
> 이면 이에 대응하는 운동량이 시간에 대해 보존된다는 의미이다
> ex) $\frac{\partial L}{\partial\phi}$ → 각운동량 보존, $\frac{\partial L}{\partial\rho}$ → 선운동량 보존
>
> ![[mp2_p88_conserved.jpg]]

**지금 정리**: $\partial L/\partial\phi=0$이 곧 보존량은 아니다. 그것을 Euler–Lagrange 방정식에 넣으면
$$
\frac{d}{dt}(\partial L/\partial\dot\phi)=0
$$
이 되어, 보존되는 것은 정준 운동량
$$
P_\phi=\partial L/\partial\dot\phi
$$
(필기의 "$P_i=\partial L/\partial q_i$"는 "$P_i=\partial L/\partial\dot q_i$"로 바로잡는다). 또 $\rho$는 지름 좌표라서 $\partial L/\partial\rho=0$이어도 선운동량이 아니라 $m\dot\rho$ 같은 지름 방향 정준 운동량이 보존된다. 선운동량은 평행 이동 좌표 $x$가 빠졌을 때 보존된다.

**문제에서 쓰인 모양**: 원뿔면 위 운동에서 $\phi$가 $L$에 없어 각운동량 보존 (2학기 문제집 3-3). 중심력 문제의 $m\rho^2\dot\phi$ 보존 (2학기 문제집 3-2).

**함께 볼 노트**: [[첫 적분]] · [[Lagrange 역학]] · [[교환하면 고유벡터를 공유한다]] · [[전자기장의 각운동량]]

출처: 강의자료 2학기 2장 2.3절 · 2학기 문제집 3 풀이 (수리물리2 67–68쪽, 86–88쪽)

---

**7 범함수 미분** 4/4 · 앞: [[Lagrange 역학]] · 다음: [[수반, 유니터리, Hermite 행렬]]
