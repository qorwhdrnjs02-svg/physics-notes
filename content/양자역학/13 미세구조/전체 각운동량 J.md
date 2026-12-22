---
title: "전체 각운동량 J"
tags:
  - 양자역학/미세구조
---

> [!abstract] 요지
> 궤도와 스핀을 더한 $\vec J=\vec L+\vec S$이다. 스핀-궤도 결합은 $L_z$, $S_z$와 교환하지 않지만 $J^2$, $J_z$와는 교환한다. 그래서 $|n\,l\,j\,m_j\rangle$이 좋은 상태이다.

$$
\vec L\cdot\vec S=\frac12\left(J^2-L^2-S^2\right),\qquad j=l\pm\frac12,\qquad m_j=m_l+m_s
$$

| 연산자 | $H_0$와 | $\vec L\cdot\vec S$와 |
| --- | --- | --- |
| $L^2,\ S^2$ | 교환한다 | 교환한다 |
| $L_z,\ S_z$ | 교환한다 | 교환하지 않는다 |
| $J^2,\ J_z$ | 교환한다 | 교환한다 |

- **$J$도 각운동량**: $\vec L$과 $\vec S$가 서로 교환하므로
  $$
  [J_i,J_j]=i\hbar\sum_k\epsilon_{ijk}J_k
  $$
  [[각운동량의 양자화]]의 결과가 그대로 적용된다.
- **$[J_z,\vec L\cdot\vec S]=0$의 뜻**: $\vec L$과 $\vec S$를 함께 돌리면 내적이 변하지 않는다. 하나만 돌리면 변한다.
- **$j$의 값**: [[각운동량 덧셈 규칙]]에서 $l+\frac12$과 $l-\frac12$ 둘이다. $l=0$이면 $\frac12$ 하나뿐이다. 스핀이 궤도와 같은 쪽인가 반대쪽인가로 볼 수 있다.
- **상태의 수**:
  $$
  (2l+1)\times2=(2l+2)+2l
  $$
  $l=1$이면 $6=4+2$이다.
- **두 기저**: 곱 상태 $|n\,l\,m_l\,m_s\rangle$는 $\{L^2,S^2,L_z,S_z\}$의, 결합 상태 $|n\,l\,j\,m_j\rangle$는 $\{L^2,S^2,J^2,J_z\}$의 동시 고유상태이다. 전자는 언제나 $s=\frac12$이어서 $s$는 적지 않는다.
- **두 기저를 잇는 계수**: [[Landé g 인자]]에서 구한다.

## 생각 흐름

> [!quote] 내 필기에서 (77쪽)
> $|\tfrac12,\tfrac12\rangle$ : $\alpha|1,0\rangle|\!\uparrow\rangle+\beta|1,1\rangle|\!\downarrow\rangle$
>
> $|\tfrac32,\tfrac32\rangle$ : $|1,1\rangle|\!\uparrow\rangle$
>
> *$\alpha$, $\beta$를 어떻게 계산하는지는 보류
>
> ![[qm_p77_hold.jpg]]

**지금 정리**: 에너지를 구하는 데에는 계수가 필요 없어서 미뤄 두었다. $J^2$, $L^2$, $S^2$의 고유값만으로 $\langle\vec L\cdot\vec S\rangle$가 나오기 때문이다. 계수가 필요해진 것은 $\langle S_z\rangle$를 구할 때이다.

출처: 필기 74–77쪽, 86쪽

---

**13 미세구조** 4/5 · 앞: [[스핀-궤도 결합]] · 다음: [[미세구조 공식]]
