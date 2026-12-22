---
title: "Gauss 법칙"
tags:
  - 전기자기학/정전기
---

> [!abstract] 요지
> 닫힌 면을 지나는 전기 선속은 그 안에 든 전하를 $\epsilon_0$로 나눈 값이다(Gauss's law). 대칭이 있으면 적분이 곱셈이 되어 전기장을 바로 얻는다.

$$
\oint_S\vec E\cdot d\vec a=\frac{Q_{\text{enc}}}{\epsilon_0},\qquad\nabla\cdot\vec E=\frac{\rho}{\epsilon_0}
$$

- **유도**: Coulomb 법칙의 발산을 구하면
  $$
  \nabla\cdot(\hat\eta/\eta^2)=4\pi\delta^3(\boldsymbol\eta)
  $$
  덕분에 $\rho/\epsilon_0$만 남는다. [[Dirac 델타 함수]]에서 이어진다.
- **쓸 수 있는 대칭 셋**: 대칭마다 가우스 면을 다르게 잡는다.
  - 구 대칭: 구면으로 잡는다.
  - 무한 원통 대칭: 원통으로 잡는다. 옆면만 남는다.
  - 무한 평면 대칭: 납작한 상자로 잡는다. 윗면과 아랫면만 남는다.
- **안 세는 면**: $\vec E\cdot\hat n=0$인 면은 선속에 들어가지 않는다(Example 2.4의 원통 양 끝).
- **$\rho$, $\sigma$, $\lambda$ 읽기**: 부피 전하인지, 껍질인지, 선인지에 따라 $Q_{\text{enc}}$를 구하는 적분이 달라진다.
- **고르게 대전된 구**: 반지름 $R$, 전하 $q$인 속이 찬 구이다. 밖에서는 점전하와 같고, 안에서는
  $$
  \vec E=\frac{1}{4\pi\epsilon_0}\frac{q}{R^3}\vec r
  $$
  로 중심에서 0이다.
- **두 평행판**: 바깥은 0, 사이는 $\sigma/\epsilon_0$이다(Example 2.6).

<iframe src="../../widgets/em_gauss.htm" title="Gauss 면을 키우며 구의 전기장과 전위를 보는 그림" width="100%" height="470" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: Gauss 면의 반지름을 바꾸면 면 안에 든 전하와 그 자리의 전기장이 나온다. 속이 찬 구와 구 껍질을 바꾸어 견준다.*

## 생각 흐름

> [!quote] 내 필기에서 (Sol2 15쪽, Example 2.7)
> i) $\vec E_{\text{in}}=0$ → 전하밀도가 존재하지 않을 뿐더러
>
> \*상쇄돼서 애초에 전기장 0..
>
> ![[em_s2p15_cancel.jpg]]

**지금 정리**: 고르게 대전된 구 껍질 안에서 $E=0$인 이유를 두 가지로 말할 수 있다. 가우스 면 안에 전하가 없다는 것과, 껍질 각 부분의 전기장이 서로 상쇄된다는 것이다. 같은 사실의 두 설명이다.

> [!quote] 내 필기에서 (Sol2 15쪽, Problem 2.21)
> \* $\rho$, $\sigma$, $\lambda$ 로 부피인지, Shell 인지 … 구분
>
> $E_{\text{out}}=\frac{1}{4\pi\epsilon_0}\frac{q}{r^2}\hat r$ ; 점전하로 생각할 수 있잖나…
>
> ![[em_s2p15_gauss.jpg]]

**지금 정리**: 문제에 $\rho$, $\sigma$, $\lambda$ 중 무엇이 주어졌는지 보고 $Q_{\text{enc}}$를 구하는 적분을 고른다. 구 대칭이면 바깥에서는 전하가 모두 중심에 모인 점전하와 같다.

**함께 볼 노트**: [[전기장과 중첩 원리]] · [[정전기 경계 조건]] · [[Ampère 법칙]] · [[대칭으로 성분을 지운다]]

출처: 강의 자료 2.2절, 풀이 노트 Sol2 8–15쪽

---

**2 정전기학** 2/7 · 앞: [[전기장과 중첩 원리]] · 다음: [[전위]]
