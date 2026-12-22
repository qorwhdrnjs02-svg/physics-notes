---
title: "Maxwell 관계식"
tags:
  - 열및통계물리학/열역학
---

> [!abstract] 요지
> 직접 잴 수 없는 엔트로피의 변화를 잴 수 있는 $p$, $V$, $T$의 변화로 바꾸어 주는 식이다.

$$
\left(\frac{\partial S}{\partial V}\right)_T=\left(\frac{\partial p}{\partial T}\right)_V\ (dF),\qquad-\left(\frac{\partial S}{\partial p}\right)_T=\left(\frac{\partial V}{\partial T}\right)_p\ (dG)
$$

- **만드는 법**: $df=A\,dx+B\,dy$이면
  $$
  (\partial A/\partial y)_x=(\partial B/\partial x)_y
  $$
- **고르는 법**: 고정된 변수가 자연변수인 [[열역학 퍼텐셜]]을 쓴다. $(T,V)$이면 $dF$, $(T,p)$이면 $dG$이다.
- **함께 쓰는 항등식**:
  $$
  \left(\frac{\partial y}{\partial x}\right)_f=-\frac{(\partial f/\partial x)_y}{(\partial f/\partial y)_x}
  $$
  "$f$가 고정"이라는 조건을 두 편미분의 비로 바꾼다.
- **쓰이는 곳**: [[네 가지 과정을 한 틀로|네 가지 과정]]과 [[응답계수]]에 쓴다. $V$와 $N$의 쌍으로는 [[입자 수 요동과 압축률|입자 수 요동]]에 쓴다.
- **수학으로는**: 상태함수의 전미분 $df=\partial_if\,dx^i$에서 두 번 미분한 값이 순서와 무관하다는 것이다. 전미분은 [[기울기와 퍼텐셜]]에 있다.

> [!question] 걸렸던 곳
> 항등식의 음의 부호가 어디서 나오는지 몰랐다.
> → $df=0$으로 놓고 한 항을 반대편으로 넘기면 나온다.

**함께 볼 노트**: [[고정된 것부터 정한다]]

출처: 필기 38–40쪽

---

**2 열역학** 7/13 · 앞: [[열역학 퍼텐셜]] · 다음: [[퍼텐셜 최소 원리]]
