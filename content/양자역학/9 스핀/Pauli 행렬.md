---
title: "Pauli 행렬"
tags:
  - 양자역학/스핀
---

> [!abstract] 요지
> Pauli 행렬은 스핀 ½의 연산자를 2×2 행렬로 쓴 것이다. 스핀을 어느 축으로 재어도 결과는 $\pm\hbar/2$뿐이다.

$$
\vec S=\frac\hbar2\vec\sigma,\qquad\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$

- **만드는 법**: 사다리 공식은 다음 결과를 준다.
  $$
  S_+|\!\downarrow\rangle=\hbar|\!\uparrow\rangle,\qquad S_+|\!\uparrow\rangle=0
  $$
  이 결과로 $S_\pm$의 행렬을 적고
  $$
  S_x=\frac12(S_++S_-),\qquad S_y=\frac{1}{2i}(S_+-S_-)
  $$
  로 $S_x$와 $S_y$의 행렬을 만든다.
- **$\sigma_i^2=1$**: 제곱이 1이므로 $\sigma_i$의 고유값은 $\pm1$뿐이다. 그래서 스핀을 어느 축으로 재어도 $\pm\hbar/2$가 나온다.
- **반교환**: $i\ne j$이면
  $$
  \sigma_i\sigma_j=-\sigma_j\sigma_i
  $$
- **임의의 축**: 단위벡터 $\hat n$에 대해
  $$
  (\hat n\cdot\vec\sigma)^2=1
  $$
  이다. 그래서 $z$축에 대해 얻은 결과가 모든 방향에 그대로 성립한다.
- **대각합이 0**: $\sigma_i$의 대각합이 0이므로 두 고유값의 합이 0이다. 그래서 $S_i$의 고유값은 $+\hbar/2$와 $-\hbar/2$가 하나씩이다.
- **검산**:
  $$
  \begin{gathered}
  S^2=\frac34\hbar^2\begin{pmatrix}1&0\\0&1\end{pmatrix}\\[4pt]
  s(s+1)=\frac34
  \end{gathered}
  $$
  과 맞는다.
- **수리물리에서**: 연산자를 기저로 적어 행렬을 만드는 법은 [[선형사상과 행렬]]에, 고유벡터를 구하는 순서는 [[대각화와 고유값]]에 있다. $\sigma_i$는 Hermite이면서($\sigma_i^\dagger=\sigma_i$) 유니터리이다($\sigma_i^\dagger\sigma_i=\sigma_i^2=1$). 그래서 고유값이 실수이면서 크기 1인 $\pm1$뿐이다([[수반, 유니터리, Hermite 행렬]]).

**함께 볼 노트**: [[스핀 측정]] · [[각운동량의 양자화]] · [[관측량과 Hermite 연산자]] · [[Dirac 표기법]]

출처: 필기 27–28쪽

---

**9 스핀** 2/4 · 앞: [[스핀 ½]] · 다음: [[스핀 측정]]
