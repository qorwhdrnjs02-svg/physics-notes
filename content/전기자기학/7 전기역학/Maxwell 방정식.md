---
title: "Maxwell 방정식"
tags:
  - 전기자기학/전기역학
---

> [!abstract] 요지
> Maxwell 방정식(Maxwell's equations)은 전하와 전류가 어떻게 전기장과 자기장을 만드는지를 네 식에 모은 것이다. 이 네 식에 Lorentz 힘 법칙을 더하면 고전 전기역학 전체가 된다.

$$
\begin{aligned}
\nabla\cdot\vec E&=\frac{\rho}{\epsilon_0}&\qquad\nabla\times\vec E&=-\frac{\partial\vec B}{\partial t}\\
\nabla\cdot\vec B&=0&\qquad\nabla\times\vec B&=\mu_0\vec J+\mu_0\epsilon_0\frac{\partial\vec E}{\partial t}
\end{aligned}
$$

- **각 식의 이름과 자리**:

| 식 | 이름 | 처음 나온 노트 | 정적인 경우와 다른 점 |
| --- | --- | --- | --- |
| $\nabla\cdot\vec E=\rho/\epsilon_0$ | Gauss 법칙 | [[Gauss 법칙]] | 같다 |
| $\nabla\cdot\vec B=0$ | 이름 없음 | [[정자기장의 발산과 회전]] | 같다 |
| $\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}$ | Faraday 법칙 | [[Faraday 법칙]] | 오른쪽이 0이 아니다 |
| $\nabla\times\vec B=\mu_0\vec J+\mu_0\epsilon_0\frac{\partial\vec E}{\partial t}$ | Ampère 법칙과 Maxwell의 보정 | [[변위 전류]] | 둘째 항이 더해졌다 |

- **힘**: 장이 전하에 주는 힘은
  $$
  \vec F=q(\vec E+\vec v\times\vec B)
  $$
  ([[Lorentz 힘과 전하의 운동]]).
- **연속 방정식은 따로 넣지 않는다**: 넷째 식에 발산을 취하고 첫째 식을 넣으면
  $$
  \nabla\cdot\vec J=-\frac{\partial\rho}{\partial t}
  $$
  가 나온다. 그래서 전하 보존은 Maxwell 방정식 안에 들어 있다.
- **장이 정해지는 까닭**: 먼 곳에서 0으로 가는 벡터장은 발산과 회전을 모두 알면 하나로 정해진다([[Helmholtz 정리]]). Maxwell 방정식의 네 식은 $\vec E$와 $\vec B$ 각각의 발산과 회전을 준다.
- **대칭**: 전하와 전류가 없는 곳에서는
  $$
  \vec E\to\vec B,\qquad \vec B\to-\mu_0\epsilon_0\vec E
  $$
  로 바꾸어도 식이 그대로이다. 전하나 전류가 있으면 이 대칭이 깨진다. 전하는 있지만 자기 전하는 없기 때문이다. 자기 전하(자기 홀극)는 아직 발견되지 않았다.
- **바뀌는 장은 서로를 만든다**: 바뀌는 자기장이 전기장을 만들고, 바뀌는 전기장이 자기장을 만든다. 그래서 전하가 없는 빈 공간에서도 장이 스스로 퍼져 나간다. 장이 퍼져 나가는 속력은
  $$
  \frac{1}{\sqrt{\mu_0\epsilon_0}}=c
  $$
  이다. 파동 방정식을 얻는 과정은 현대광학의 [[전자기 평면파]]에 있다.

## 물질 속에서

- **새로 생기는 전류**: 편극이 시간에 따라 바뀌면 속박 전하가 움직인다. 이 전하의 흐름이 편극 전류 $\vec J_p=\frac{\partial\vec P}{\partial t}$이다. 편극 전류는 자화에서 나오는 [[속박 전류]] $\vec J_b=\nabla\times\vec M$과 다르다.
- **전하와 전류를 나누면**:
  - $\rho=\rho_f+\rho_b=\rho_f-\nabla\cdot\vec P$
  - $\vec J=\vec J_f+\vec J_b+\vec J_p=\vec J_f+\nabla\times\vec M+\frac{\partial\vec P}{\partial t}$
- **자유 전하와 자유 전류로 적은 꼴**: $\vec D=\epsilon_0\vec E+\vec P$([[전기 변위 D]]),
  $$
  \vec H=\frac{1}{\mu_0}\vec B-\vec M
  $$
  ([[보조장 H]])를 쓰면 다음과 같다.

$$
\begin{aligned}
\nabla\cdot\vec D&=\rho_f&\qquad\nabla\times\vec E&=-\frac{\partial\vec B}{\partial t}\\
\nabla\cdot\vec B&=0&\qquad\nabla\times\vec H&=\vec J_f+\frac{\partial\vec D}{\partial t}
\end{aligned}
$$

- **닫으려면**: $\vec D$, $\vec H$를 $\vec E$, $\vec B$로 잇는 물질의 관계식이 더 있어야 한다. 선형 물질에서는 $\vec D=\epsilon\vec E$, $\vec H=\frac1\mu\vec B$이다([[선형 유전체]], [[선형 자성체]]).
- **경계 조건**: 네 식의 적분 꼴을 경계에 걸친 얇은 상자와 얇은 고리에 쓰면 경계 조건이 나온다. $\hat n$은 물질 2에서 물질 1로 향하는 단위 법선이다.
  1. $D^\perp_1-D^\perp_2=\sigma_f$
  2. $B^\perp_1-B^\perp_2=0$
  3. $\vec E^\parallel_1-\vec E^\parallel_2=0$
  4. $\vec H^\parallel_1-\vec H^\parallel_2=\vec K_f\times\hat n$
- **쓰이는 곳**: 이 네 조건이 빛이 경계에서 반사하고 굴절하는 비율을 정한다([[Fresnel 방정식]]). 정적인 경우의 조건은 [[정전기 경계 조건]], [[유전체의 경계 조건]], [[정자기 경계 조건]]에 있다.

**함께 볼 노트**: [[전기와 자기의 대응]] · [[Helmholtz 정리]] · [[변위 전류]] · [[Faraday 법칙]] · [[전자기 평면파]] · [[Poynting 정리]]

출처: 강의 자료 7.3절

---

**7 전기역학** 7/7 · 앞: [[변위 전류]] · 다음: [[Poynting 정리]]
