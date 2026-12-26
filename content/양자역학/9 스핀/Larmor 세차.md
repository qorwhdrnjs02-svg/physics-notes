---
title: "Larmor 세차"
tags:
  - 양자역학/스핀
---

> [!abstract] 요지
> Larmor 세차(Larmor precession)는 자기장 속에서 스핀의 기대값 벡터가 자기장 둘레를 일정한 각속도로 도는 현상이다.

$$
H=-\gamma BS_z,\qquad\chi(t)=\begin{pmatrix}\cos\frac\theta2\,e^{i\gamma Bt/2}\\[1mm]\sin\frac\theta2\,e^{-i\gamma Bt/2}\end{pmatrix},\qquad\omega=\gamma B
$$

- **자기모멘트**: 고전역학에서 도는 전하의 자기모멘트는 $\vec\mu=\frac{q}{2m}\vec L$이다. 스핀의 자기모멘트는 $\vec\mu=\gamma\vec S$로 쓰고, 자기장 속에서 스핀의 에너지는 $H=-\vec\mu\cdot\vec B$이다.
- **풀이**: $H$가 대각이어서 $\chi$의 두 성분이 따로 움직인다. 위 성분에는 $e^{i\gamma Bt/2}$가, 아래 성분에는 $e^{-i\gamma Bt/2}$가 붙는다.
- **기대값**:
  $$
  \begin{gathered}
  \langle S_x\rangle=\frac\hbar2\sin\theta\cos(\gamma Bt)\\[4pt]
  \langle S_y\rangle=-\frac\hbar2\sin\theta\sin(\gamma Bt)\\[4pt]
  \langle S_z\rangle=\frac\hbar2\cos\theta
  \end{gathered}
  $$
  $z$ 성분은 시간에 따라 변하지 않는다.
- **그림**: 길이가 $\hbar/2$이고 $z$축과 각 $\theta$를 이루는 벡터가 $z$축 둘레를 돈다.
- **미분방정식으로 보면**: $\dot\chi=-\frac i\hbar H\chi$는 상수 계수 연립 1계 선형 방정식이다. $-iH/\hbar$의 고유값이 순허수라서 두 성분의 크기는 그대로이고 위상만 돈다([[연립 선형 방정식과 고유값]]).
- **쓰이는 곳**: [[스핀-궤도 결합]]과 [[Zeeman 효과]]도 같은 에너지 $-\vec\mu\cdot\vec B$에서 출발한다. 통계역학에서는 이 에너지로 [[스핀 ½ 상자성]]을 계산한다.
- **양자정보에서**: 두 성분의 상대 위상이 도는 것이 세차이다. 이 위상이 스핀마다 무작위로 흩어지면 평균에서 비대각 성분이 사라진다([[결잃음]]).

## 생각 흐름

> [!quote] 내 필기에서 (31쪽)
> 초기조건 선택 (일단 받아들이기 → 결과에 맞추는 영역)
>
> $|\alpha(0)|^2+|\beta(0)|^2=1$ ⇒ choose $\alpha(0)=\cos\frac\theta2$, $\beta(0)=\sin\frac\theta2$
>
> ![[qm_p31_initial.jpg]]

**지금 정리**: 처음에는 이 초기 조건을 이유 없이 받아들였다. 기대값을 구하고 나면 초기 조건의 뜻이 보인다. 이 초기 조건은 $z$축에서 $\theta$만큼 기운 방향을 가리키는 스핀이다. $\theta=0$이면 스핀이 위를, $\theta=\pi$이면 아래를 가리킨다.

**함께 볼 노트**: [[정상상태]] · [[Ehrenfest 정리]] · [[극성 분자의 토크와 힘]] · [[자기 쌍극자의 토크와 힘]]

출처: 필기 30–32쪽

---

**9 스핀** 4/4 · 앞: [[스핀 측정]] · 다음: [[두 스핀의 덧셈]]
