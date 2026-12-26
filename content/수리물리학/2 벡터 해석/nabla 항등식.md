---
title: "nabla 항등식"
tags:
  - 수리물리학/벡터해석
---

> [!abstract] 요지
> nabla 항등식은 기울기, 발산, 회전을 겹치거나 곱에 작용시킨 식들이다. 이 식들은 외우지 않아도 Levi-Civita 기호와 곱의 미분 법칙으로 그때그때 만들 수 있다.

$$
\nabla\times(\nabla f)=0,\qquad\nabla\cdot(\nabla\times u)=0,\qquad\nabla\times(\nabla\times u)=\nabla(\nabla\cdot u)-\Delta u
$$

- **언제 꺼내나**: Maxwell 방정식에서 파동방정식을 끌어낼 때, 곱의 발산이나 회전을 풀어 쓸 때, 어떤 장이 퍼텐셜이나 벡터 퍼텐셜을 갖는지 볼 때 이 항등식을 쓴다.
- **쓰는 순서**:
  1. $\nabla$를 $\partial_i$로, 벡터곱을 $\epsilon_{ijk}$로 바꾼다.
  2. 곱이 있으면 곱의 미분 법칙으로 $\partial$를 각 인자에 하나씩 작용시킨다.
  3. $\epsilon\epsilon$ 축약으로 $\delta$를 만든다([[벡터곱과 Levi-Civita 기호]]).
  4. 다시 벡터 기호로 묶는다.
- **0이 되는 둘**: $\partial_i\partial_j$는 $i,j$에 대칭이고 $\epsilon_{ijk}$는 $i,j$에 반대칭이므로, 둘을 곱해 더하면 0이다. 그래서 기울기의 회전은 0이고, 회전의 발산도 0이다.
- **곱에 작용할 때**: 곱의 미분 법칙을 쓰면 다음 식을 얻는다.
  $$
  \begin{gathered}
  \nabla(fg)=f\nabla g+g\nabla f\\[4pt]
  \nabla\cdot(fu)=f\nabla\cdot u+u\cdot\nabla f\\[4pt]
  \nabla\times(fu)=f\nabla\times u-u\times\nabla f\\[4pt]
  \nabla\cdot(u\times w)=w\cdot(\nabla\times u)-u\cdot(\nabla\times w)
  \end{gathered}
  $$
- **검산**: 결과의 각 항이 원래 식과 같은 종류(스칼라 또는 벡터)인지, 각 항에서 미분의 횟수가 같은지 확인한다.
- **현대광학에서**: 진공의 Maxwell 방정식에 회전을 한 번 더 걸고 $\nabla\times(\nabla\times E)=\nabla(\nabla\cdot E)-\Delta E$와 $\nabla\cdot E=0$을 쓰면 파동방정식이 나온다([[전자기 평면파]]).

## 생각 흐름

**문제에서 쓰인 모양**: Levi-Civita 기호로 $\nabla\times(\nabla f)=0$과 곱의 항등식 증명하기 (문제집 3-6). 문제집 3은 풀이가 남아 있지 않다.

**함께 볼 노트**: [[벡터곱과 Levi-Civita 기호]] · [[발산과 Gauss 정리]] · [[회전과 Stokes 정리]] · [[전자기 평면파]]

출처: 강의자료 2장 2.5절

---

**2 벡터 해석** 5/5 · 앞: [[회전과 Stokes 정리]]
