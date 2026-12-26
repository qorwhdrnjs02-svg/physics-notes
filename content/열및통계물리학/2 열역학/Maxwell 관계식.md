---
title: "Maxwell 관계식"
tags:
  - 열및통계물리학/열역학
---

> [!abstract] 요지
> Maxwell 관계식은 직접 잴 수 없는 엔트로피의 변화를, 잴 수 있는 $p$, $V$, $T$의 변화로 바꾸어 주는 식이다.

$$
\left(\frac{\partial S}{\partial V}\right)_T=\left(\frac{\partial p}{\partial T}\right)_V\ (dF),\qquad-\left(\frac{\partial S}{\partial p}\right)_T=\left(\frac{\partial V}{\partial T}\right)_p\ (dG)
$$

- **만드는 법**: 상태함수 $f$의 전미분이 $df=A\,dx+B\,dy$이면, $f$를 두 번 미분하는 순서를 바꾸어도 값이 같으므로
  $$
  (\partial A/\partial y)_x=(\partial B/\partial x)_y
  $$
- **고르는 법**: 문제에서 고정된 변수를 자연변수로 갖는 [[열역학 퍼텐셜]]을 고른다. 변수가 $(T,V)$이면 $dF$에서, $(T,p)$이면 $dG$에서 관계식을 만든다.
- **함께 쓰는 항등식**: 아래 항등식은
  $$
  \left(\frac{\partial y}{\partial x}\right)_f=-\frac{(\partial f/\partial x)_y}{(\partial f/\partial y)_x}
  $$
  "$f$가 고정"이라는 조건이 붙은 편미분을 $f$의 두 편미분의 비로 바꾼다.
- **쓰이는 곳**: [[네 가지 과정을 한 틀로|네 가지 과정]]과 [[응답계수]]를 계산할 때 이 관계식으로 $S$의 미분을 없앤다. [[입자 수 요동과 압축률|입자 수 요동]]을 계산할 때는 $V$와 $N$을 변수로 하는 관계식을 쓴다.
- **수학으로는**: 상태함수의 전미분이 $df=\partial_if\,dx^i$일 때, $f$를 두 변수로 한 번씩 미분한 값은 미분하는 순서와 무관하다. Maxwell 관계식은 이 성질을 열역학 퍼텐셜에 적용한 것이다. 전미분은 [[기울기와 퍼텐셜]]에 있다.

> [!question] 걸렸던 곳
> 항등식의 음의 부호가 어디서 나오는지 몰랐다.
> → $f$의 전미분을 $df=0$으로 놓고 두 항 가운데 하나를 반대편으로 넘기면 음의 부호가 생긴다.

**함께 볼 노트**: [[고정된 것부터 정한다]]

출처: 필기 38–40쪽

---

**2 열역학** 7/13 · 앞: [[열역학 퍼텐셜]] · 다음: [[퍼텐셜 최소 원리]]
