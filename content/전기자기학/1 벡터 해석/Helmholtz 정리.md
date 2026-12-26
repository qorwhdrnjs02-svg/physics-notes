---
title: "Helmholtz 정리"
tags:
  - 전기자기학/벡터해석
---

> [!abstract] 요지
> Helmholtz 정리(Helmholtz theorem)는 무한대에서 0으로 가는 벡터장이 발산과 회전만으로 하나로 정해진다는 정리이다. 회전이 0인 장은 스칼라 퍼텐셜의 기울기로, 발산이 0인 장은 벡터 퍼텐셜의 회전으로 쓸 수 있다.

$$
\nabla\times\vec F=0\iff\vec F=-\nabla V,\qquad
\nabla\cdot\vec F=0\iff\vec F=\nabla\times\vec A
$$

- **정리 1, 회전이 없는 장**(irrotational): 다음 넷은 서로 같은 말이다.
  1. 어디서나 $\nabla\times\vec F=0$이다.
  2. $\int_a^b\vec F\cdot d\vec l$이 경로에 무관하다.
  3. 닫힌 경로에서
     $$
     \oint\vec F\cdot d\vec l=0
     $$
  4. $\vec F=-\nabla V$로 쓸 수 있다.
- **정리 2, 발산이 없는 장**(solenoidal): 다음 넷도 서로 같은 말이다.
  1. 어디서나 $\nabla\cdot\vec F=0$이다.
  2. $\int\vec F\cdot d\vec a$가 경계만 같으면 면에 무관하다.
  3. 닫힌 면에서
     $$
     \oint\vec F\cdot d\vec a=0
     $$
  4. $\vec F=\nabla\times\vec A$로 쓸 수 있다.
- **부호**: 수학에서는 $\vec F=\nabla V$로 써도 된다. $\vec F$가 전기장일 때만 관례대로 $-$를 붙여 전위를 정의한다.
- **정전기장**: 전기장은 $\nabla\times\vec E=0$이므로 정리 1에 따라 [[전위]]가 있다. 강의 2.3절이 이 정리를 다시 불러와서 전위를 정의한다.
- **정자기장**: 자기장은 $\nabla\cdot\vec B=0$이므로 정리 2에 따라 [[벡터 전위]] $\vec A$가 있다.
- **구멍이 없어야 한다**: 정리 1이 성립하려면 영역에 구멍이 없어야 한다. 이 조건은 수업에서 다루지 않았다. 긴 솔레노이드 바깥에서는 $\nabla\times\vec A=0$인데도
  $$
  \oint\vec A\cdot d\vec l\ne0
  $$
  [[솔레노이드의 벡터 퍼텐셜]]과 [[Aharonov–Bohm 효과]]가 바로 이 예외에서 나온다.
- **수리물리학에서**: 정리 1의 서로 같은 조건들은 [[기울기와 퍼텐셜]]에, 구멍이 있을 때의 반례는 [[회전과 Stokes 정리]]에도 있다.
- **열역학과 같은 구조**: 경로에 무관한 적분이 있으면 끝점만으로 정해지는 함수가 생긴다. [[상태함수와 경로함수]]에서 $U$가 상태함수인 까닭도 이와 같다.

## 생각 흐름

> [!quote] 내 필기에서 (Sol1 31쪽)
> \* The theory of Vector field
>
> i) $\nabla\times\vec F=0\to\vec F=-\nabla V$  \* electric field / Potential field 등 특별한 물리적 언급이 없다면 $\vec F=\nabla V$ 로 계산
>
> ![[em_s1p31_vectorfield.jpg]]

> [!quote] 내 필기에서 (Sol2 14쪽)
> \* $\nabla\times\vec F=0\to\vec F=-\nabla V$
>
> ↳ 경로에 무관한 보존장
>
> ![[em_s2p14_conservative.jpg]]

**지금 정리**: 두 필기 모두 정리 1을 적은 것이다. 31쪽의 필기는 부호를 고르는 법을 적은 것이다. 문제가 "퍼텐셜을 구하라"고만 하면 $\vec F=\nabla V$로 두고, 전기장의 전위를 구할 때만 $-$를 붙인다. 14쪽의 필기는 회전이 0이라는 것과 적분이 경로에 무관하다는 것이 같은 말이라고 적은 것이다.

**함께 볼 노트**: [[전위]] · [[기울기와 퍼텐셜]] · [[위상은 경로를 따라 쌓인다]] · [[정자기장의 발산과 회전]] · [[Maxwell 방정식]]

출처: 강의 자료 1.6절, 2.3절, 풀이 노트 Sol1 31–33쪽, Sol2 14쪽

---

**1 벡터 해석** 3/3 · 앞: [[Dirac 델타 함수]] · 다음: [[전기장과 중첩 원리]]
