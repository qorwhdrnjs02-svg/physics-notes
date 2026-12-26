---
title: "구좌표 Laplace 방정식"
tags:
  - 전기자기학/특수방법
---

> [!abstract] 요지
> 구좌표 Laplace 방정식의 해는 전위가 $\phi$에 의존하지 않으면 $r^l$이나 $r^{-(l+1)}$에 $P_l(\cos\theta)$를 곱한 것들의 합이다. 경계 조건으로 둘 중 하나를 버리고, 남은 계수는 Legendre 직교성으로 뽑는다.

$$
V(r,\theta)=\sum_{l=0}^\infty\left(A_lr^l+\frac{B_l}{r^{l+1}}\right)P_l(\cos\theta),\qquad
A_l=\frac{2l+1}{2R^l}\int_0^\pi V_0(\theta)P_l(\cos\theta)\sin\theta\,d\theta
$$

- **지름 부분**:
  $$
  \frac{d}{dr}\left(r^2\frac{dR}{dr}\right)=l(l+1)R
  $$
  이 식은 Euler 방정식이라서 $R=r^k$를 넣으면 $k=l$ 또는 $k=-(l+1)$이 나온다.
- **각도 부분**: 각도 부분은 Legendre 방정식이고, 그 풀이는 [[Legendre 방정식의 급수해]]에 있다.
- **$\phi$에도 의존하면**: $\phi$ 부분의 해는 $\Phi=e^{im\phi}$이다. 한 바퀴 돌아 제자리에 오면 $\Phi$의 값도 처음과 같아야 하므로 $m$은 정수이다. 일반해는
  $$
  \sum_{l,m}\left(A_{lm}r^l+\frac{B_{lm}}{r^{l+1}}\right)P_l^m(\cos\theta)e^{im\phi}
  $$
  이다(강의 보충 자료). 각도 부분을 묶은 함수가 [[구면조화함수와 연관 Legendre 함수]]이다.
- **어느 쪽을 버리나**: 구 안에서는 원점에서 발산하는 $B_l$ 항을 버리고, 구 밖에서는 무한대에서 발산하는 $A_l$ 항을 버린다.
- **표면 전위가 주어진 구**: 표면 전위가 $V_0=k\sin^2(\theta/2)$이면 구 안의 전위는 다음과 같다.
  $$
  V_{\text{in}}=\frac k2\left(1-\frac rR\cos\theta\right)\quad(\text{Example 3.6})
  $$
- **균일 전기장 속의 대전되지 않은 도체 구**:
  $$
  V=-E_0\left(r-\frac{R^3}{r^2}\right)\cos\theta,\qquad \sigma=3\epsilon_0E_0\cos\theta\quad(\text{Example 3.8})
  $$
- **표면 전하가 $k\cos\theta$인 구**: 구 안의 전위는
  $$
  V=\frac{k}{3\epsilon_0}r\cos\theta
  $$
  이고, 구 안의 장은 균일하다. 구 밖의 전위는 $\frac{kR^3}{3\epsilon_0}\frac{\cos\theta}{r^2}$이고, 구 밖의 장은 쌍극자 장이다(Example 3.9). 이 문제는 [[속박 전하]]의 고르게 편극된 구와 같은 문제이다.
- **양자역학과 같은 판단**: [[지름 방정식]]에서도 원점에서 발산하는 $\rho^{-l}$과 무한대에서 발산하는 해를 버렸다. 각도 부분은 [[구면조화함수]]와 같은 방정식이고, $m$이 정수인 이유도 같다.

<iframe src="../../widgets/em_sphere_field.htm#cond" title="고른 전기장 속 도체 구 둘레의 전기장선을 보는 그림" width="100%" height="520" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: Example 3.8의 도체 구이다. 전기장선이 표면에 수직으로 닿고, 유도 전하는 $\cos\theta$에 비례한다. 유전체 구로 바꾸면 [[유전체의 경계 조건]]의 Example 4.7이 된다.*

## 생각 흐름

> [!quote] 내 필기에서 (Sol3 46쪽)
> \* O.D.E를 풀 때. (일반적)
>
> ① '보조방정식'을 풀 때 → 방정식의 $R''$, $R'$, $R$ 앞에 붙은 계수들이 모두 상수일 때.
>
> ② '$R=r^k$'를 가정할 때. (특수 케이스) → 미분의 차수와 계수의 차수가 일치할 때 사용.
>
> ![[em_s3p46_ode.jpg]]

**지금 정리**: 지름 방정식
$$
r^2R''+2rR'-l(l+1)R=0
$$
은 필기의 ②에 해당한다. $R''$에는 $r^2$, $R'$에는 $r$이 붙어 미분 차수와 $r$의 차수가 같으므로 $R=r^k$를 넣는다.
> [!quote] 내 필기에서 (Sol3 50쪽)
> $\Phi(\phi)=Ce^{im\phi}$ ($m=0,\pm1,\pm2,\dots$) 라는 해를 구할 수 있는 이유.
>
> \* Separate 방정식을 풀기 위해 Radial 항수를 $\mu$ 라고 한 것 마냥 여기서는 일단
> $$
> \frac1\Phi\frac{d^2\Phi}{d\phi^2}=-m^2
> $$
> ($m=0,1,2,\dots$) 이라고 하자.
>
> 이때 우리는 $\Phi$가 $\Phi(\phi)=\Phi(\phi+2m\pi)$ 인 주기함수임을 알고 있다.
>
> i)
> $$
> \frac{d^2\Phi}{d\phi^2}-m^2\Phi=0
> $$
> 의 형태일 때, 일반해 → $Ae^{m\phi}+Be^{-m\phi}$ 는 주기성을 만족하지 않는다.
>
> ii)
> $$
> \frac{d^2\Phi}{d\phi^2}+m^2\Phi=0
> $$
> 의 형태일 때, 일반해 → $Ae^{im\phi}+Be^{-im\phi}$ 는 주기성을 만족한다.
>
> ![[em_s3p50_phi.jpg]]

**지금 정리**: 주기성이 분리 상수의 부호를 정한다. 지수함수는 한 바퀴 돌아도 처음 값으로 돌아오지 않는다. 그래서 분리 상수는 $-m^2$이어야 하고,
$$
e^{im(\phi+2\pi)}=e^{im\phi}
$$
가 되려면 $m$은 정수이다. "Radial 항수"는 지름 방정식을 떼어 낼 때 둔 분리 상수를 가리킨다.

> [!quote] 내 필기에서 (Sol3 53쪽, Example 3.6)
> \* 예를 들어
> $$
> V_0(\theta)=k\sin^2(\theta/2)
> $$
> 인 경우에 대해 →
> $$
> \frac k2(1-\cos\theta)=\frac k2P_0(\cos\theta)-\frac k2P_1(\cos\theta)
> $$
> 이고
>
> → 따라서 $l=0,1$ 에서만 의미를 갖는다는 것을 알 수 있고 … 그 외의 경우에 대해 ($l\ne0,1$) → $A_l=0$ 이다
>
> ![[em_s3p53_l01.jpg]]

**지금 정리**: 경계의 함수를 처음부터 $P_l$로 다시 쓸 수 있으면 적분할 필요가 없다. 양변의 계수를 비교해 읽기만 하면 된다.

> [!quote] 내 필기에서 (Sol3 57쪽, Example 3.8)
> \* 문제에서 구하라고 하지는 않았지만 유도전하는 다음과 같다 … $=3\epsilon_0E_0\cos\theta$.
>
> → $0\le\theta\le\pi$ 에서, 북반구에서 (+), 남반구에서 (−), 적도에서 '0'임을 알 수 있다.
>
> ![[em_s3p57_sigma.jpg]]

> [!quote] 내 필기에서 (Sol3 58쪽, Example 3.9)
> \* 구 내부에서 가우스법칙에 의해 퍼텐셜이 0이 되어야 할 것 같지만 이는 전하밀도가 "고르게" 퍼져 있을 때의 이야기이다. 이 경우에는 $\sigma_0(\theta)$로 퍼져 있으므로 계산이 필요하다.
>
> 더불어
> $$
> V=\frac{1}{4\pi\epsilon_0}\int\frac{\sigma(\theta)}{\eta}da
> $$
> 로 계산할 수 있지만 그렇게 하지 않는 이유는 equation을 푸는 것이 더 간단하기 때문이다.
>
> ![[em_s3p58_ex39.jpg]]

**지금 정리**: 고르게 대전된 껍질 안에서 0이 되는 것은 전위가 아니라 전기장이다(전위는 상수). 전하가 고르지 않으면 껍질 안에도 장이 생기고, $\cos\theta$ 분포에서는 그 장이 균일하다.

**함께 볼 노트**: [[구면좌표와 원통좌표의 미분 연산]] · [[정전기 경계 조건]] · [[Legendre 다항식]] · [[보조장 H]]

출처: 강의 자료 3.3절, Legendre Functions 보충, 풀이 노트 Sol3 45–60쪽

---

**3 특수한 방법** 6/7 · 앞: [[Legendre 방정식의 급수해]] · 다음: [[다중극 전개]]
