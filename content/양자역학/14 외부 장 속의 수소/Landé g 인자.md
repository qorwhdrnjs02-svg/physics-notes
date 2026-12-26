---
title: "Landé g 인자"
tags:
  - 양자역학/외부장
---

> [!abstract] 요지
> Landé $g$ 인자는 약한 자기장에서 준위가 갈라지는 간격을 정하는 수이다. $|j,m_j\rangle$가 $S_z$의 고유상태가 아니어서 $\langle S_z\rangle$를 따로 구해야 하고, 그 결과가 $g_J$에 담긴다.

$$
E_Z^{(1)}=g_J\,\mu_BB\,m_j,\qquad g_J=1+\frac{j(j+1)-l(l+1)+\frac34}{2j(j+1)}
$$

- **출발**: 약한 자기장의 1차 보정은 $J_z+S_z$의 기대값에 비례한다.
  $$
  \langle J_z+S_z\rangle=m_j\hbar+\langle S_z\rangle
  $$
- **상태를 곱 상태로 푼다**:
  $$
  m_j=m_l+m_s
  $$
  이므로
  $$
  |j,m_j\rangle=\alpha\,|m_j-\tfrac12\rangle|\!\uparrow\rangle+\beta\,|m_j+\tfrac12\rangle|\!\downarrow\rangle
  $$
- **계수 정하기**:
  $$
  J^2=L^2+S^2+2L_zS_z+L_+S_-+L_-S_+
  $$
  를 양변에 작용시키고 두 곱 상태의 계수를 비교한다.
- **결과**: $j=l+\frac12$이면
  $$
  \alpha=\sqrt{\frac{l+m_j+\frac12}{2l+1}},\qquad \beta=\sqrt{\frac{l-m_j+\frac12}{2l+1}}
  $$
  $j=l-\frac12$이면
  $$
  \alpha=-\sqrt{\frac{l-m_j+\frac12}{2l+1}},\qquad \beta=\sqrt{\frac{l+m_j+\frac12}{2l+1}}
  $$
- **기대값**:
  $$
  \langle S_z\rangle=\frac\hbar2\left(|\alpha|^2-|\beta|^2\right)=\pm\frac{m_j\hbar}{2l+1}
  $$
  그래서 전자 하나에서는
  $$
  g_J=1\pm\frac{1}{2l+1}
  $$
  이다. 맨 위의 식은 이 결과를 $j$와 $l$로 쓴 것이다.
- **예**: $l=0$이면 $g_J=2$이다. $l=1$이면 $j=\frac12$에서 $g_J=\frac23$이고 $j=\frac32$에서 $g_J=\frac43$이다.
- **쓰이는 곳**: 통계역학의 상자성에서 준위 간격에 들어가는 $g$가 이것이다([[일반 j 상자성]]).

**지금 정리**: [[각운동량 덧셈 규칙]]에서 "참고만", [[전체 각운동량 J]]에서 "보류"로 넘겼던 계수가 여기서 정해졌다. 미세구조의 에너지만 구할 때에는 이 계수가 필요 없었다. 결합 상태를 고유상태로 갖지 않는 연산자 $S_z$의 기대값을 구하게 되면서 계수가 필요해졌다.

**함께 볼 노트**: [[Zeeman 효과]] · [[같은 공간을 다르게 쪼갠다]]

출처: 필기 87–89쪽

---

**14 외부 장 속의 수소** 3/4 · 앞: [[Zeeman 효과]] · 다음: [[Stark 효과]]
