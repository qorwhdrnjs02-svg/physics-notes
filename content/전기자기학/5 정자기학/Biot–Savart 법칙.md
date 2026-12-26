---
title: "Biot–Savart 법칙"
tags:
  - 전기자기학/정자기
---

> [!abstract] 요지
> Biot–Savart 법칙(Biot–Savart law)은 정상 전류가 만드는 자기장을 전류의 작은 조각마다 나오는 $\frac{d\vec l'\times\hat\eta}{\eta^2}$의 합으로 구하는 법칙이다. 이 법칙은 정전기학의 Coulomb 법칙에 해당하고, 자기장도 중첩 원리를 따른다.

$$
\vec B(\vec r)=\frac{\mu_0}{4\pi}I\int\frac{d\vec l'\times\hat\eta}{\eta^2},\qquad\boldsymbol\eta=\vec r-\vec r'
$$

- **기호**: $\vec r$은 장을 구하는 점, $\vec r'$은 전류가 있는 점, $\boldsymbol\eta$는 전류에서 장을 구하는 점까지의 벡터이다.
  $$
  \mu_0=4\pi\times10^{-7}\ \mathrm{N/A^2}
  $$
  는 진공의 투자율이다.
- **면 전류와 부피 전류**: 전류가 면이나 부피에 흐르면 $I\,d\vec l'$을 $\vec K\,da'$이나 $\vec J\,d\tau'$로 바꾼다.
- **쓰는 순서**:
  1. $d\vec l'$과 $\boldsymbol\eta$를 좌표로 적는다. 둘은 다른 벡터이다.
  2. $d\vec l'\times\hat\eta$를 구한다.
  3. 대칭으로 사라지는 성분을 먼저 지운다.
  4. 남은 성분만 적분한다.
- **대표 결과**:

| 전류 | 자기장 |
| --- | --- |
| 무한 직선 도선, 거리 $s$ | $\frac{\mu_0I}{2\pi s}\hat\phi$ |
| 반지름 $R$인 원형 고리, 축 위 높이 $z$ | $\frac{\mu_0I}{2}\frac{R^2}{(R^2+z^2)^{3/2}}\hat z$ |
| 유한한 솔레노이드, 축 위 ($\theta_1$, $\theta_2$는 그 점에서 양 끝을 보는 각, $n$은 단위 길이당 감은 수) | $\frac{\mu_0nI}{2}(\cos\theta_2-\cos\theta_1)\hat z$ |

- **나란한 두 전류 사이의 힘**: 두 도선이 단위 길이마다 주고받는 힘은
  $$
  f=\frac{\mu_0}{2\pi}\frac{I_1I_2}{d}
  $$
  이다. 두 전류가 같은 방향이면 도선이 서로 끌고, 반대 방향이면 서로 민다.
- **힘을 구할 때**: 자기장을 먼저 구한 뒤, 힘을 받는 도선을 따라
  $$
  \vec F=I\int d\vec l\times\vec B
  $$
  를 한 번 더 적분한다.
- **검산**: 정 $n$각형 고리의 중심 자기장은 $n\to\infty$에서 원형 고리의 $\frac{\mu_0I}{2R}$로 간다(Problem 5.8).
- **전기와 자기의 세기**: 나란히 달리는 두 선전하에서 자기 인력이 전기 척력과 같아지는 속력은
  $$
  v=\frac{1}{\sqrt{\epsilon_0\mu_0}}=c\quad(\text{Problem 5.13})
  $$
  보통 속력에서는 자기력이 전기력보다 훨씬 작다.

## 생각 흐름

> [!quote] 내 필기에서 (Sol5 16쪽, Example 5.6)
> $\hat r$은 어차피 $\hat x\cos\phi+\hat y\sin\phi$ 이기 때문에
>
> 각각을 한 주기 $(0,2\pi)$만큼에 대해 적분하면
>
> '0'이 되는 것.
>
> 뿐만 아니라 직관적으로 생각해도
>
> → 각각 맞은편의
>
> 벡터끼리 상쇄되어
>
> 남아있는 총 벡터의 합은
>
> '0'가 되는 것.
>
> ![[em_s5p16_cancel.jpg]]

**지금 정리**: Example 5.6은 원형 고리의 축 위 자기장을 구하는 예제이다. 원통좌표의 $\hat r$(책의 $\hat s$)은 자리마다 방향이 달라서 적분 밖으로 꺼낼 수 없다. $\hat r$을 고정된 $\hat x$, $\hat y$로 풀어 쓰면 그 성분은 한 바퀴 적분에서 0이 된다. "맞은편끼리 상쇄된다"는 논증을 쓰면 계산하기 전에 이 성분을 지울 수 있다. 이런 논증은 [[대칭으로 성분을 지운다]]에 모았다.

> [!quote] 내 필기에서 (Sol5 19쪽, Problem 5.9)
> \*원점과 Point of interest가 같은 상황.
>
> $\vec\eta$ = (point of interest − source)
>
> ≠ $d\vec l$, $d\vec l$은 전류의 미소 방향성분
>
> ![[em_s5p19_eta.jpg]]

**지금 정리**: 장을 구하는 점이 원점이면 $\boldsymbol\eta=-\vec r'$이 되어 $d\vec l'$과 헷갈리기 쉽다. $\boldsymbol\eta$는 "어디서 어디까지"를 나타내고, $d\vec l'$은 "전류가 어느 쪽으로 흐르나"를 나타낸다.

> [!quote] 내 필기에서 (Sol5 20쪽, Problem 5.10)
> \*도선을 대표하는 한 점에서 자기장을 구한 뒤에
>
> $F(P)=I\int d\vec l\times\vec B(P)$로 또 적분하는 것을 인지하는 것이 핵심.
>
> ![[em_s5p20_twice.jpg]]

**지금 정리**: 도선 사이의 힘을 구할 때는 적분을 두 번 한다. 한 도선의 자기장을 Biot–Savart 적분으로 구하고, 그 장 속에서 다른 도선의 각 조각이 받는 힘을 다시 적분한다.
**함께 볼 노트**: [[전기장과 중첩 원리]] · [[Ampère 법칙]] · [[점 하나의 응답을 더한다]] · [[벡터곱과 Levi-Civita 기호]]

출처: 강의 자료 5.2절, 풀이 노트 Sol5 14–25쪽

---

**5 정자기학** 4/9 · 앞: [[전류 밀도와 연속 방정식]] · 다음: [[Ampère 법칙]]
