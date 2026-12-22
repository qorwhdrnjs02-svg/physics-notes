---
title: "상태 벡터와 Hilbert 공간"
tags:
  - 양자역학/형식론
---

> [!abstract] 요지
> 양자 상태는 Hilbert 공간의 벡터이다(Hilbert space). 지금까지 쓴 파동함수는 그런 벡터의 한 가지 모습이고, 제곱적분할 수 있는 함수들이 내적을 갖춘 벡터공간을 이룬다는 것이 바탕이다.

$$
\langle f|g\rangle=\int_{-\infty}^{\infty}f^*(x)\,g(x)\,dx,\qquad\int|f|^2dx<\infty
$$

- **왜 벡터로 바꾸나**: 파동함수 $\psi(x)$로 적을 수 없는 상태가 있다. 스핀은 복소수 두 개 $\binom ab$로 적는다([[스핀 ½]]). 함수와 숫자 묶음을 한 틀에 넣으려면 둘 다 벡터로 본다.
- **벡터공간**: 더하기와 상수배가 그 안에서 닫혀 있고 여덟 가지 규칙을 지키는 모임이다([[벡터공간과 기저]]). $2\times2$ 행렬 전체는 벡터공간이다. $z$ 성분이 양수인 3차원 벡터의 모임은 아니다. $-1$을 곱하면 밖으로 나간다.
- **함수도 벡터**: 구간 위의 함수들은
  $$
  |f\rangle+|g\rangle=|f+g\rangle,\qquad a|f\rangle=|af\rangle
  $$
  로 벡터공간이 된다.
- **$L^2$이 닫혀 있는 까닭**:
  $$
  |f+g|^2\le2|f|^2+2|g|^2
  $$
  이므로 제곱적분할 수 있는 두 함수의 합도 제곱적분할 수 있다.
- **내적**:
  $$
  \langle f|g\rangle=\langle g|f\rangle^*,\qquad \langle f|f\rangle\ge0,
  $$
  오른쪽 벡터에 대해 선형이다. 왼쪽에서 상수를 꺼내면 켤레가 붙는다. $L^2$에서는
  $$
  |\langle f|g\rangle|\le\frac12\int\left(|f|^2+|g|^2\right)dx
  $$
  라서 내적이 언제나 유한하다([[함수공간과 내적]]).
- **Hilbert 공간**: 내적을 갖추고 완비인 벡터공간이다.
- **중첩**: $|\psi\rangle$와 $|\chi\rangle$가 상태이면 $\alpha|\psi\rangle+\beta|\chi\rangle$도 상태이다. Schrödinger 방정식이 선형이라는 것과 같은 말이다.
- **필기가 끝나는 곳**: 수업 필기는 첫 공리 "계의 성질은 Hilbert 공간의 상태 벡터가 모두 정한다"까지 적고 끝난다. 측정과 시간 변화에 대한 공리, 교환자로 쓴 일반적인 불확정성 원리는 필기에 없다.

## 생각 흐름

> [!quote] 내 필기에서 (수업 필기 53쪽)
> \* Formalism.
>
> ↳ 사실 $\psi$로 모든 상태를 기술할 수 없고…
>
> "Vector" → "Vector space"
>
> ↳ Quantum state = A vector in Hilbert space
>
> ![[qm1_b53_formalism.jpg]]

**지금 정리**: [[시간에 무관한 Schrödinger 방정식]]에서 "$\psi(x)$를 무한차원의 vector라고 생각"한 것을 여기서 정식으로 한다. 규격화
$$
\int|\psi|^2dx=1
$$
은 벡터의 길이가 1이라는 말이 되고, $c_n$을 뽑던 적분은 내적이 된다.

**함께 볼 노트**: [[Dirac 표기법]] · [[관측량과 Hermite 연산자]] · [[벡터공간과 기저]] · [[함수공간과 내적]] · [[스핀 ½]]

출처: 수업 필기 53–56, 63쪽

---

**6 형식론** 1/3 · 앞: [[유한 사각 우물]] · 다음: [[Dirac 표기법]]
