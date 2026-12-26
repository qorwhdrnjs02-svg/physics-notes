---
title: "Ehrenfest 정리"
tags:
  - 양자역학/파동함수
---

> [!abstract] 요지
> Ehrenfest 정리는 위치와 운동량의 기댓값이 고전역학의 운동 방정식을 따른다는 정리이다. 위치 기댓값의 변화율은 $\langle p\rangle/m$이고, 운동량 기댓값의 변화율은 힘의 기댓값이다.

$$
\frac{d\langle x\rangle}{dt}=\frac{\langle p\rangle}{m},\qquad\frac{d\langle p\rangle}{dt}=\left\langle-\frac{\partial V}{\partial x}\right\rangle
$$

- **유도**:
  $$
  \frac{d\langle p\rangle}{dt}=-i\hbar\int\partial_t\left(\Psi^*\partial_x\Psi\right)dx
  $$
  에 Schrödinger 방정식을 넣는다. $V$가 없는 항은 부분적분을 두 번 하면 서로 지워진다. $V$가 있는 항에서는 $-\Psi^*(\partial_xV)\Psi$만 남는다.
- **뜻**: $-\partial_xV$는 고전역학에서 힘이다. 그래서 두 식을 합치면 위치의 기댓값과 힘의 기댓값이 Newton 제2법칙 꼴의 식을 만족한다.
- **기댓값을 구하는 법**: 어떤 물리량 $Q$이든 그 연산자를 $\Psi^*$와 $\Psi$ 사이에 넣고 적분한다.
  $$
  \langle Q\rangle=\int\Psi^*\,Q(\hat x,\hat p)\,\Psi\,dx
  $$
  ([[운동량 연산자]]).
- **주의**: $\langle-\partial_xV\rangle$는 $\langle x\rangle$ 자리에서의 힘 $-V'(\langle x\rangle)$와 같지 않다. $V$가 2차 이하이거나(자유 입자, 조화진동자) 파동 묶음이 아주 좁을 때에만 두 값이 같다. 이 주의는 수업 필기에 없다.
- **쓰이는 곳**: 파동 묶음 전체가 $p/m$으로 움직인다는 사실은 [[위상 속도와 군속도]]에서 다시 나온다. 스핀의 기댓값이 고전 자석처럼 도는 것이 [[Larmor 세차]]이다.

## 생각 흐름

> [!quote] 내 필기에서 (수업 필기 8쪽)
> $=\left\langle-\frac{\partial V(x)}{\partial x}\right\rangle$ → 포텐셜의 $\frac{d}{dx}$ → 고전역학에서 힘이라고 부르는 양
>
> ∴ 고전역학에서 $\frac{dp}{dt}=\frac{\partial V}{\partial x}$ 가 되는 것과 동일
>
> ![[qm1_b08_force.jpg]]

**지금 정리**: 파동함수는 퍼져 있어도 그 평균은 고전 입자처럼 힘을 받아 움직인다. 고전역학의 식은 $\frac{dp}{dt}=-\frac{\partial V}{\partial x}$이다(필기의 마지막 줄에는 음의 부호가 빠져 있다).

**함께 볼 노트**: [[운동량 연산자]] · [[위상 속도와 군속도]] · [[Larmor 세차]]

출처: 수업 필기 8–9쪽 · 정리 필기 5–6쪽

---

**1 파동함수** 5/6 · 앞: [[운동량 연산자]] · 다음: [[불확정성 원리]]
