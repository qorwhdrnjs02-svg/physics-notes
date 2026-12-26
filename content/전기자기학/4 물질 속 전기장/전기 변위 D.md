---
title: "전기 변위 D"
tags:
  - 전기자기학/물질
---

> [!abstract] 요지
> 전기 변위 $\vec D$는 $\epsilon_0\vec E$에 편극 $\vec P$를 더한 장이다. 전하를 우리가 넣은 자유 전하와 물질이 만든 속박 전하로 나누고, 속박 전하의 몫을 $\vec P$로 바꾸어 장 쪽으로 옮기면 이 장이 나온다. $\vec D$의 Gauss 법칙에는 자유 전하만 남는다.

$$
\vec D\equiv\epsilon_0\vec E+\vec P,\qquad\nabla\cdot\vec D=\rho_f,\qquad\oint\vec D\cdot d\vec a=Q_{f,\text{enc}}
$$

- **어디서 나오나**:
  $$
  \epsilon_0\nabla\cdot\vec E=\rho_b+\rho_f=-\nabla\cdot\vec P+\rho_f
  $$
  이 식에서 $\nabla\cdot\vec P$를 왼쪽으로 옮기면 $\vec D$의 Gauss 법칙이 된다.
- **$\vec D$에는 Coulomb 법칙이 없다**(강의 자료의 경고): $\nabla\times\vec D=\nabla\times\vec P$이고, $\nabla\times\vec P$가 늘 0은 아니다. 그래서 $\vec D$를 자유 전하만으로 $\frac{1}{4\pi}\int\frac{\rho_f\hat\eta}{\eta^2}d\tau'$처럼 구할 수 없다. 발산과 회전이 둘 다 있어야 장이 정해진다([[Helmholtz 정리]]).
- **언제 쓰나**(강의 자료의 조언): 구, 원통, 평면처럼 대칭이 있을 때만 $\oint\vec D\cdot d\vec a$로 $\vec D$를 바로 구한다. 대칭이 없으면 다른 방법을 쓴다.
- **경계 조건**:
  $$
  \begin{gathered}
  D^\perp_{\text{위}}-D^\perp_{\text{아래}}=\sigma_f\\[4pt]
  \vec D^\parallel_{\text{위}}-\vec D^\parallel_{\text{아래}}=\vec P^\parallel_{\text{위}}-\vec P^\parallel_{\text{아래}}
  \end{gathered}
  $$
  이 조건은 [[유전체의 경계 조건]]에서 쓴다.

<iframe src="../../widgets/em_polarized.htm#dfield" title="고르게 편극된 구의 전기 변위를 보는 그림" width="100%" height="480" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: 자유 전하가 없는 편극된 구이다. $\nabla\cdot\vec D=0$이지만 $\vec D$는 0이 아니고 선이 닫힌 고리를 이룬다. 전기장 $\vec E$로 바꾸어 보면 선이 속박 전하에서 시작하고 끝난다.*

## 생각 흐름

> [!quote] 내 필기에서 (Sol3 82쪽)
> \* 대체 전기장
>
> → 유전체 속에서 편극밀도에 의해 속박전하가 생기는데, 따라서 총 전하밀도를
> $$
> \rho=\rho_{\text{속박}}+\rho_{\text{자유}}
> $$
> 로서 이야기 할 수 있고
> $$
> \int\nabla\cdot\vec E\,d\tau=\int\frac{\rho}{\epsilon_0}d\tau
> $$
> 를 통해
>
> $\epsilon_0(\nabla\cdot\vec E)=\rho=\rho_{\text{속박}}+\rho_{\text{자유}}=-\nabla\cdot\vec P+\rho_{\text{자유}}$
>
> → $\epsilon_0\nabla\cdot(\vec E+\vec P)=\rho_{\text{자유}}$ 이므로
>
> ![[em_s3p82_D.jpg]]

**지금 정리**: 필기의 마지막 줄은
$$
\nabla\cdot(\epsilon_0\vec E+\vec P)=\rho_f
$$
이고, $\epsilon_0$는 $\vec P$에 붙지 않는다. "대체 전기장"이라는 이름처럼 $\vec D$는 전기장 자리에 대신 쓰는 보조 장이다. 속박 전하의 Coulomb 법칙까지 대신해 주지는 않는다.

**함께 볼 노트**: [[Gauss 법칙]] · [[속박 전하]] · [[보조장 H]]

출처: 강의 자료 4.3절, 풀이 노트 Sol3 82쪽

---

**4 물질 속 전기장** 4/6 · 앞: [[속박 전하]] · 다음: [[선형 유전체]]
