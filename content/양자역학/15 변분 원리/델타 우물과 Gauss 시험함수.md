---
title: "델타 우물과 Gauss 시험함수"
tags:
  - 양자역학/변분
---

> [!abstract] 요지
> 이 노트는 정확한 답을 아는 델타 함수 우물에 Gauss 함수를 시험함수로 넣어 [[변분 원리]]를 확인한 예제를 다룬다. 이렇게 구한 에너지의 최솟값은 정확한 바닥상태 에너지보다 높다.

$$
\langle H\rangle=\frac{\hbar^2b}{2m}-\alpha\sqrt{\frac{2b}{\pi}}\quad\Rightarrow\quad\langle H\rangle_{min}=-\frac{m\alpha^2}{\pi\hbar^2}\ \ge\ -\frac{m\alpha^2}{2\hbar^2}=E_{gs}
$$

- **설정**:
  $$
  H=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}-\alpha\delta(x)
  $$
  이고 시험함수는
  $$
  \psi=Ae^{-bx^2}
  $$
  이다. 시험함수를 규격화하면
  $$
  |A|^2=\sqrt{2b/\pi}
  $$
- **두 기대값**:
  $$
  \langle T\rangle=\frac{\hbar^2b}{2m},\qquad \langle V\rangle=-\alpha|A|^2=-\alpha\sqrt{\frac{2b}{\pi}}
  $$
- **최소**: $b=\frac{2m^2\alpha^2}{\pi\hbar^4}$일 때 $\langle H\rangle$가 최소가 된다. 이때
  $$
  \langle T\rangle\propto b,\qquad \langle V\rangle\propto b^{1/2}
  $$
  이므로 최소점에서
  $$
  \langle T\rangle=-\frac12\langle V\rangle
  $$
- **비교**: 두 에너지의 계수는 근삿값에서 $\frac1\pi\approx0.32$이고 정확한 값에서 $\frac12$이다. 시험함수로 구한 에너지는 정확한 깊이의 64%쯤까지 내려간다.
- **Gauss 적분**:
  $$
  \int_{-\infty}^{\infty}e^{-2bx^2}dx=\sqrt{\frac{\pi}{2b}}
  $$
  를 쓴다.
- **모양의 차이**: 정확한 해 $e^{-\kappa|x|}$는 원점에서 꺾이고 Gauss 함수는 매끈하다. 두 함수의 모양이 달라도 에너지는 꽤 가깝게 나온다.
- **수리물리에서**: δ 퍼텐셜이 그 점의 값만 뽑는 성질은 [[δ 함수]]에, 완전제곱과 미분으로 Gauss 적분을 푸는 법은 [[Gauss 적분]]에 있다.

<iframe src="../../widgets/delta_var.htm" title="Gauss 시험함수의 폭을 바꾸며 에너지를 보는 그림" width="100%" height="440" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: 폭을 어떻게 바꾸어도 정확한 값 아래로 내려가지 않는다. 가장 낮은 점이 가장 좋은 추정이다.*

**함께 볼 노트**: [[변분 원리]] · [[헬륨의 바닥상태]] · [[델타 함수 우물]] · [[Dirac 델타 함수]]

출처: 필기 94–96쪽

---

**15 변분 원리** 2/3 · 앞: [[변분 원리]] · 다음: [[헬륨의 바닥상태]]
