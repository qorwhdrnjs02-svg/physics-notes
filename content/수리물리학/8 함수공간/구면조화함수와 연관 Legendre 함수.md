---
title: "구면조화함수와 연관 Legendre 함수"
tags:
  - 수리물리학/함수공간
---

> [!abstract] 요지
> 구면조화함수(spherical harmonics) $Y_\ell^m(\theta,\phi)$는 단위 구면 위의 Laplacian의 고유함수이다. 고유값 방정식을 변수분리하면 $\phi$ 부분은 $e^{im\phi}$이고, $\theta$ 부분은 연관 Legendre 함수(associated Legendre functions) $P_\ell^m(\cos\theta)$이다. $-\Delta_{S^2}$의 고유값은 $\ell(\ell+1)$이다.

$$
-\Delta_{S^2}=-\frac{1}{\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta)-\frac{1}{\sin^2\theta}\partial_\phi^2,\qquad -\Delta_{S^2}Y_\ell^m=\ell(\ell+1)\,Y_\ell^m
$$

$$
Y_\ell^m=(-1)^m\sqrt{\frac{2\ell+1}{4\pi}\frac{(\ell-m)!}{(\ell+m)!}}\,P_\ell^m(\cos\theta)\,e^{im\phi},\qquad P_\ell^m(x)=(1-x^2)^{m/2}\frac{d^m}{dx^m}P_\ell(x)
$$

- **언제 꺼내나**: 구대칭 문제에서 해의 각도 부분이 필요할 때 구면조화함수를 쓴다. 구 안팎의 Laplace 방정식, 수소 원자, 각운동량 문제가 모두 그런 예이다.
- **쓰는 순서**:
  1. $$
     f=g(\theta)h(\phi)
     $$
     로 변수분리한다.
  2. $h''=-m^2h$를 푼다. $h(0)=h(2\pi)$이어야 하므로 $m$은 정수이다.
  3. $x=\cos\theta$로 바꾸면
     $$
     \big((1-x^2)g'\big)'+\big[\ell(\ell+1)-\frac{m^2}{1-x^2}\big]g=0
     $$
  4. $m=0$이면 해는 [[Legendre 다항식]]이고, 아니면 $P_\ell$을 $m$번 미분해 $P_\ell^m$을 만든다.
- **$|m|\le\ell$인 까닭**: $P_\ell$은 $\ell$차 다항식이라 $\ell$번보다 많이 미분하면 0이다.
- **음의 $m$**: 식에 $m^2$만 들어 있으므로 $m$과 $-m$이 같은 식을 푼다.
- **내적의 $\sin\theta$**: 구면 위의 내적에는 $\sin\theta$가 들어간다.
  $$
  \langle Y_\ell^m,Y_{\ell'}^{m'}\rangle=\int_0^\pi d\theta\int_0^{2\pi}d\phi\,\sin\theta\,\overline{Y_\ell^m}Y_{\ell'}^{m'}=\delta_{\ell\ell'}\delta_{mm'}
  $$
  $\sin\theta$는 구면의 넓이 요소이다([[곡선좌표의 거리 텐서]]).
- **전개**: 구면 위의 함수는
  $$
  f(\theta,\phi)=\sum_{\ell,m}a_{\ell m}Y_\ell^m
  $$
  으로 쓰고, 계수는 내적으로 구한다.
  $$
  a_{\ell m}=\langle Y_\ell^m,f\rangle
  $$
- **검산**: 가장 낮은 두 함수는 다음과 같다.
  $$
  Y_0^0=\frac1{\sqrt{4\pi}},\qquad Y_1^0=\sqrt{\frac3{4\pi}}\cos\theta
  $$
  구면 전체에서 $|Y_0^0|^2$을 적분하면 1이다.
- **다른 과목에서**: 양자역학에서는 구면조화함수를 $L^2$와 $L_z$의 고유함수로 보고 사다리 연산자로 만들었다([[구면조화함수]]). 이 노트에서는 구면조화함수를 미분방정식의 고유함수로 구한다. 남은 $r$ 부분은 [[지름 방정식]]에서 푼다.

## 생각 흐름

특수함수 자료 7쪽의 Review 필기는 3장에서 배운 것을 구면좌표에 옮겨 적은 것이다.

> [!quote] 내 필기에서 (특수함수 자료 7쪽)
> \* Review
>
> → $-\Delta\psi=-\nabla^2\psi=E\psi$ (Linear operator.)
>
> ↳ In Spherical Coordinate.
>
> $\psi_{\ell m}$ (eigen function, Spherical harmonics) → $\psi(\theta,\phi)=\sum_{\ell,m}a_{\ell m}\psi_{\ell m}(\theta,\phi)$ $(-\ell\le m\le\ell)$
>
> ![[mp2_f5p07_review.jpg]]

**지금 정리**: (필기의 $P^\ell_m$은 위아래 첨자가 바뀌었고 $P_\ell^m$이 맞다. 규격화 상수도 빠져 있다.) 줄거리는 맞다. $-\Delta$는 선형 연산자이고, 구면좌표에서 그 고유함수가 구면조화함수이며, 구면 위의 함수는 모두 구면조화함수들의 합으로 쓴다. 이 전개는 Fourier 급수를 구면 위의 함수로 옮긴 것이다.

**문제에서 쓰인 모양**: 연관 Legendre 방정식에서 $P_\ell^m$의 꼴과 Rodrigues 꼴을 유도 (2학기 문제집 5-3). 대전된 구 껍질의 퍼텐셜을 구면조화함수로 전개하고 계수를 내적으로 구하기 (5-4).

**함께 볼 노트**: [[Legendre 다항식]] · [[곡선좌표의 미분 연산]] · [[구면조화함수]] · [[지름 방정식]] · [[Fourier 급수]] · [[구좌표 Laplace 방정식]]

출처: 강의자료 2학기 3장 3.2.5절 · 특수함수 자료 필기 7쪽, 24쪽 · 2학기 문제집 5 풀이 (특수함수 자료 40–43쪽)

---

**8 함수공간** 7/7 · 앞: [[Legendre 다항식]] · 다음: [[물리의 편미분방정식]]
