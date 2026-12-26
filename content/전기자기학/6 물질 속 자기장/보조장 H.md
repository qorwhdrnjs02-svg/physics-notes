---
title: "보조장 H"
tags:
  - 전기자기학/자성체
---

> [!abstract] 요지
> 보조장 $\vec H$(auxiliary field)는 $\vec B/\mu_0$에서 자화 $\vec M$을 뺀 장이다. 전체 전류를 자유 전류와 속박 전류로 나누고 속박 전류를 장 쪽으로 넘기면 이 장이 나온다. 그래서 $\vec H$의 Ampère 법칙에는 자유 전류만 남는다. 우리가 직접 조절하는 전류는 자유 전류이므로 실험에서는 $\vec H$가 더 다루기 쉽다.

$$
\vec H\equiv\frac{1}{\mu_0}\vec B-\vec M,\qquad\nabla\times\vec H=\vec J_f,\qquad\oint\vec H\cdot d\vec l=I_{f,\text{enc}}
$$

- **유도**:
  $$
  \frac{1}{\mu_0}\nabla\times\vec B=\vec J_f+\vec J_b=\vec J_f+\nabla\times\vec M
  $$
  에서 $\nabla\times\vec M$을 왼쪽으로 넘긴다.
- **쓰는 순서**:
  1. 대칭이 있으면 자유 전류만 세어 $\vec H$를 구한다.
  2. $$
     \vec B=\mu_0(\vec H+\vec M)
     $$
     으로 $\vec B$를 구한다. 물질 밖에서는 $\vec M=0$이다.
  3. 필요하면 $\vec M$에서 속박 전류를 구해 검산한다.
- **조심할 것**: 회전만으로는 장이 정해지지 않는다.
  $$
  \nabla\cdot\vec H=-\nabla\cdot\vec M
  $$
  이어서 발산이 0이 아닐 수 있다.
  - 자유 전류가 없다고 해서 $\vec H=0$인 것은 아니다. 막대자석 둘레에는 자유 전류가 없지만 $\vec H\ne0$이다.
  - Ampère 법칙으로 $\vec H$를 바로 얻을 수 있는 것은 원통, 평면, 솔레노이드, 토로이드 대칭이 있을 때뿐이다.
- **전기와 견주면**: $\vec H$는 전기의 [[전기 변위 D]]에 해당한다. $\vec D$의 Gauss 법칙에 자유 전하만 들어가듯이 $\vec H$의 Ampère 법칙에는 자유 전류만 들어간다. 다만 $\vec D=\epsilon_0\vec E+\vec P$에서는 $\vec P$를 더하고, $\vec H$에서는 $\vec B$를 $\mu_0$로 나눈 뒤 $\vec M$을 뺀다.
- **경계 조건**:
  - $H^\perp_{\text{위}}-H^\perp_{\text{아래}}=-\left(M^\perp_{\text{위}}-M^\perp_{\text{아래}}\right)$
  - $\vec H^\parallel_{\text{위}}-\vec H^\parallel_{\text{아래}}=\vec K_f\times\hat n$
- **자유 전류가 없는 곳에서**: $\nabla\times\vec H=0$이므로 $\vec H=-\nabla W$로 쓸 수 있고, $\nabla^2W=\nabla\cdot\vec M$이 된다. 이 식은 정전기학의 Poisson 방정식과 같은 꼴이어서 3장의 방법을 그대로 쓸 수 있다(Problem 6.15).
- **공동 속의 장 (Problem 6.13)**: 자성체에 구멍을 파는 것은 그 자리에 $-\vec M$인 물체를 겹쳐 놓는 것과 같다. 아래 표의 $\vec B_0$, $\vec H_0$는 구멍을 파기 전 그 자리의 장이고, 표의 $\vec B$와 $\vec H$는 구멍의 중심에서의 값이다.

| 구멍의 모양 | $\vec B$ | $\vec H$ |
| --- | --- | --- |
| 구 | $\vec B_0-\frac23\mu_0\vec M$ | $\vec H_0+\frac13\vec M$ |
| $\vec M$과 나란한 긴 바늘 | $\vec B_0-\mu_0\vec M$ | $\vec H_0$ |
| $\vec M$에 수직인 얇은 원판 | $\vec B_0$ | $\vec H_0+\vec M$ |

<iframe src="../../widgets/em_magsphere.htm#H" title="고르게 자화된 구의 H" width="100%" height="480" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: 자유 전류가 하나도 없는데도 $\vec H$는 0이 아니다. 구 안에서 $\vec H=-\frac13\vec M$이고, 장선은 표면의 "자기 전하" $\vec M\cdot\hat n$에서 나와 반대쪽으로 들어간다.*

## 생각 흐름

Example 6.2는 자유 전류 $I$가 고르게 흐르는 긴 구리 원기둥의 안팎에서 $\vec H$를 구하는 예제이다. 구리는 약한 반자성체여서 자화가 있다.

> [!quote] 내 필기에서 (Sol6 4쪽, Example 6.2)
> \*$H$를 구할 때는 $I_{f\text{enc}}$ ('자유전류')에만 신경쓰면된다.
>
> ![[em_s6p04_Hfree.jpg]]

> [!quote] 내 필기에서 (Sol6 4쪽, Example 6.2)
> \*자화도 $\vec M$은 우리가 자기장을 구하고자 하는 관측점
>
> , 즉 '앙페르 고리 위(선상)'에 물질이 있어야 한다.
>
> ![[em_s6p04_Mwhere.jpg]]

**지금 정리**: $\vec B=\mu_0(\vec H+\vec M)$에 넣는 $\vec M$은 장을 구하는 바로 그 점의 자화이다. 고리가 물질을 감싸고 있어도 고리 위의 점이 물질 밖이면 $\vec M=0$이고 $\vec B=\mu_0\vec H$이다.

> [!quote] 내 필기에서 (Sol6 5쪽, Problem 6.12)
> 더 빠르고 강력.
>
> (b) \*문제에서 자유전류가 전혀 없다고 했으므로
>
> ↳ $\oint\vec H\cdot d\vec l=I_{f\text{enc}}=0$ 이고. 즉, 모든 공간에서 $\vec H=0$
>
> 이때, $H=\frac{1}{\mu_0}\vec B-\vec M$ 이고 → $\vec B=(\vec H+\vec M)\mu_0$
>
> ∘ 원통외부 ($s\gt R$) : 자화물질이 없어 $\vec M=0$, $\vec H=0$ → $\vec B=0$
>
> • 원통내부 ($s\lt R$) : $\vec M=ks\,\hat z$, $\vec H=0$ → $\vec B=\mu_0ks\,\hat z$
>
> ![[em_s6p05_Hzero.jpg]]

**지금 정리**: $\vec H$를 쓰는 풀이는 속박 전류를 구해 Ampère 법칙을 쓰는 (a)보다 훨씬 짧다. 다만 "자유 전류가 없으니 $\vec H=0$"은 이 문제에서만 통한다. 긴 원기둥이 축 방향으로 자화되어 있어 $\nabla\cdot\vec M=0$이고 대칭도 있기 때문이다. 같은 논리를 짧은 막대자석에 쓰면 틀린 답이 나온다.

> [!quote] 내 필기에서 (Sol6 5쪽, Problem 6.13)
> (a)
>
> \*문제를 통해 알 수 있는 조건 2가지
>
> $\vec M$이 얼어붙어 상수 취급
>
> 빈공간에서는 $\vec M_{\text{capacity}}=0$ 이므로 $\vec H_{\text{capacity}}=\frac{1}{\mu_0}\vec B_{\text{capacity}}$
>
> \*문제에서 'Hint' → Capacity를 파내는 것은 원래의 자성체에 자화가 정확히 반대($-\vec M$)인 물체를 겹쳐 놓는 것.
>
> ![[em_s6p05_cavity.jpg]]

**지금 정리**: 구멍을 "없는 것"으로 보지 않고 "반대 자화를 겹친 것"으로 보면 중첩 원리를 쓸 수 있다. 구 모양 구멍에는 자화된 구의 $\frac23\mu_0\vec M$을, 바늘 모양 구멍에는 솔레노이드의 $\mu_0\vec M$을 뺀다. (필기의 Capacity는 Cavity, 곧 공동을 잘못 적은 것이다.) 이 풀이는 유전체를 다룰 때 중첩 원리를 쓴 것과 같은 방법이다.

> [!quote] 내 필기에서 (Sol6 6쪽, Problem 6.15)
> \*$\nabla\times\vec H=\vec J_f$ 인데, $\vec J_f=0$ 이면
>
> $\nabla\times\vec H=0$ 이고, → $\vec H=-\nabla W$ 라 할 수 있고
>
> $\nabla\cdot\vec H=-\nabla\cdot\vec M$ → $\nabla^2W=\nabla\cdot\vec M$
>
> \*Spherical Coordinate에서
>
> Laplace equation
>
> ![[em_s6p06_scalarW.jpg]]

> [!quote] 내 필기에서 (Sol6 7쪽, Problem 6.15)
> → 이제 spherical Coordinate의 Laplace equation에 대해 우리가 고려할 것은 다음과 같다.
>
> i) generic solution : $W(r,\theta,\phi)$ → $W(r,\theta)$ (교과서에서는 $\phi$ Independent 한 경우에 대해서만 다룬다) ~> Solution ;
> $$
> \sum_{l=0}^\infty\left(A_lr^l+\frac{B_l}{r^{l+1}}\right)P_l(\cos\theta)
> $$
>
> ii) Boundary condition ;
>
> ① $r\le R$일 때, $r\to0$ 일때, Solution이 발산하지 않아야 하기 때문에 $B_l=0$
>
> ② $r\gt R$ 일 때, $r\to\infty$일때, Solution이 0에 수렴해야 하므로 $A_l=0$
>
> ③ $r=R$ 일때, $W_{\text{in}}=W_{\text{out}}$
>
> ④ 앞서 논의한 수직 성분의 불연속성
> $$
> \left[H^\perp_{\text{above}}-H^\perp_{\text{below}}=-\left(M^\perp_{\text{above}}-M^\perp_{\text{below}}\right)\right]
> $$
>
> ![[em_s6p07_laplaceW.jpg]]

**지금 정리**: 이 필기는 고르게 자화된 구를 세 번째 방법으로 푼 것이다. 3장의 [[구좌표 Laplace 방정식]]에서 하던 네 단계가 글자만 바뀌어 그대로 나온다. 전위 $V$ 자리에 $W$, 면전하 자리에 $\vec M\cdot\hat n$이 온다. 결과는
$$
W_{\text{in}}=\frac M3r\cos\theta,\qquad \vec H_{\text{in}}=-\frac13\vec M,\qquad \vec B_{\text{in}}=\frac23\mu_0\vec M
$$
으로 [[속박 전류]]의 답과 같다.

**함께 볼 노트**: [[전기 변위 D]] · [[속박 전류]] · [[구좌표 Laplace 방정식]] · [[경계 조건이 해를 정한다]] · [[선형 자성체]]

출처: 강의 자료 6.3절, 풀이 노트 Sol6 4–7쪽

---

**6 물질 속 자기장** 3/4 · 앞: [[속박 전류]] · 다음: [[선형 자성체]]
