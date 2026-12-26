---
title: "벡터곱과 Levi-Civita 기호"
tags:
  - 수리물리학/벡터공간
---

> [!abstract] 요지
> 벡터곱(cross product)은 3차원에서 두 벡터에 수직이고 크기가 두 벡터로 만든 평행사변형의 넓이인 벡터를 만드는 곱이다. 벡터곱의 성분은 Levi-Civita 기호 $\epsilon_{ijk}$ 하나로 쓸 수 있고, 벡터 항등식은 $\epsilon\epsilon$ 축약 공식 하나로 증명한다.

$$
(u\times w)_k=\epsilon_{ijk}u^iw^j,\qquad\epsilon_{ijk}\epsilon_{mnk}=\delta_{im}\delta_{jn}-\delta_{in}\delta_{jm}
$$

- **$\epsilon_{ijk}$**: $\epsilon_{ijk}$의 값은 $(i,j,k)$가 $(1,2,3)$을 순환한 순서이면 $+1$이고, 거꾸로 순환한 순서이면 $-1$이고, 같은 첨자가 있으면 0이다.
  $$
  e_i\times e_j=\epsilon_{ijk}e_k
  $$
- **기하로**: 벡터곱의 방향은 오른손 규칙으로 정하고, 크기는 $\|v\|\|w\|\sin\theta$이다. 벡터곱은 반대칭이고($v\times w=-w\times v$), 벡터곱에서는 결합법칙이 성립하지 않는다.
- **언제 꺼내나**: $\nabla\times$, 각운동량, 삼중곱처럼 벡터곱이 겹친 식을 풀거나 항등식을 증명할 때 Levi-Civita 기호를 쓴다.
- **쓰는 순서**:
  1. 모든 벡터곱을 $\epsilon$으로 바꾼다.
  2. 두 $\epsilon$이 공유하는 첨자를 같은 자리로 순환시킨다.
  3. 축약 공식으로 $\delta$로 바꾼다.
  4. $\delta$로 첨자를 지운다.
- **Grassmann 항등식**:
  $$
  u\times(v\times w)=v\langle u,w\rangle-w\langle u,v\rangle
  $$
  ("BAC−CAB"). 위 순서를 그대로 따르면 이 항등식이 나온다.
- **Lagrange 항등식**:
  $$
  (v\times w)\cdot(t\times u)=\langle v,t\rangle\langle w,u\rangle-\langle v,u\rangle\langle w,t\rangle
  $$
  이고, $t=v$, $u=w$로 두면 다음 식이 된다.
  $$
  \|v\times w\|^2=\|v\|^2\|w\|^2-\langle v,w\rangle^2
  $$
- **삼중곱**:
  $$
  \langle u\times v,w\rangle=\epsilon_{ijk}u^iv^jw^k
  $$
  는 평행육면체의 부피(부호 포함)이고, 세 벡터를 행으로 놓은 행렬식과 같다. 삼중곱이 0이면 세 벡터가 한 평면에 있다(선형 종속).
- **첨자 위치**: 이 노트의 식은 3차원 정규직교 기저에서만 쓰므로 위아래 첨자를 구분하지 않는다([[내적과 거리 텐서]]).
- **양자역학에서**: 각운동량 교환관계
  $$
  [L_i,L_j]=i\hbar\epsilon_{ijk}L_k
  $$
  를 Levi-Civita 기호로 적는다([[각운동량 교환관계]]).

## 생각 흐름

문제집 1-10은 벡터곱의 크기가 무엇의 넓이인지, 1-11은 삼중곱
$$
S(v)=\vec v_1\cdot(\vec v_2\times\vec v_3)
$$
가 무엇을 뜻하는지 묻는다.

> [!quote] 내 풀이에서 (문제집 1-10, 아카이브 13쪽)
> $\left(\frac12\,\overline{oa}\,\overline{ob}\cdot\sin\theta\right)\times2$ = 두벡터를 변으로 하는 삼각형의 넓이 ×2 $=\|\vec a\times\vec b\|$
>
> ![[mp1_a13_cross_area.jpg]]

> [!quote] 내 풀이에서 (문제집 1-11, 아카이브 13쪽)
> $S(v)=0$ 이면, 세 벡터가 2차원 평면 위에 있다는 의미이고 세 벡터가 Linearly dependent 하다는 의미가 된다.
>
> $$
> \|\vec v_2\times\vec v_3\|=|v_2||v_3|\cdot\sin\theta
> $$
> → $|v_2||v_3|$를 두 변으로 가지는 평행사변형의 넓이.
>
> $\vec v_1\cdot(\vec v_2\times\vec v_3)$ → $\vec v_1$을 $\vec v_2$, $\vec v_3$와 동시에 수직한 벡터 $\vec v_4$에 projection 하므로 $\vec v_1$이 $\vec v_2$와 $\vec v_3$가 이루는 평면에서 얼마나 직선거리만큼 떨어져 있나, 즉 높이가 되고 triple product는 평행 육면체의 부피가 된다.
>
> ![[mp1_a13_triple.jpg]]

**지금 정리**: 삼중곱은 "밑넓이 × 높이"이다. 밑넓이는 $\|\vec v_2\times\vec v_3\|$이고, 높이는 [[정사영과 정규직교 기저]]의 정사영 그 자체이다. 밑넓이가 0이 아닌데 부피가 0이면 높이가 0이라는 뜻이고, 이때 세 벡터는 [[벡터공간과 기저]]에서 말한 선형 종속이다.

**문제에서 쓰인 모양**: 행렬식으로 벡터곱 계산하기, $\epsilon\epsilon$ 축약으로 Lagrange 항등식 증명하기 (문제집 1-12).

**함께 볼 노트**: [[정사영과 정규직교 기저]] · [[각운동량 교환관계]] · [[Biot–Savart 법칙]]

출처: 강의자료 1장 1.3절 · 문제집 1 풀이 (아카이브 13–15쪽)

---

**1 벡터공간** 4/4 · 앞: [[정사영과 정규직교 기저]]
