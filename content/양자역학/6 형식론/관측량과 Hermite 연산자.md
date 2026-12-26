---
title: "관측량과 Hermite 연산자"
tags:
  - 양자역학/형식론
---

> [!abstract] 요지
> 관측량은 잴 수 있는 물리량이고, 양자역학에서는 관측량을 Hermite 연산자(Hermitian operator)로 나타낸다. Hermite 연산자의 고유값은 실수이고, 고유값이 다른 고유벡터는 서로 직교한다.

$$
\langle v|\hat\Omega|w\rangle^*=\langle w|\hat\Omega^\dagger|v\rangle,\qquad\text{Hermite:}\ \ \hat\Omega^\dagger=\hat\Omega
$$

- **수반**: 위의 첫째 식이 수반 연산자 $\hat\Omega^\dagger$를 정의한다. 수반은 다음 규칙을 따른다.
  $$
  \begin{gathered}
  (a\hat\Omega)^\dagger=a^*\hat\Omega^\dagger\\[4pt]
  (\hat\Omega_1+\hat\Omega_2)^\dagger=\hat\Omega_1^\dagger+\hat\Omega_2^\dagger\\[4pt]
  (\hat\Omega_1\hat\Omega_2)^\dagger=\hat\Omega_2^\dagger\hat\Omega_1^\dagger
  \end{gathered}
  $$
  곱의 수반에서는 두 연산자의 순서가 뒤집힌다.
- **$\hat x$**: $\hat x$는 실수 $x$를 곱하는 연산자라서
  $$
  \langle f|\hat x|g\rangle^*=\langle g|\hat x|f\rangle
  $$
  가 바로 나온다. 그래서 $\hat x$는 Hermite이다.
- **$\hat p$**: $\hat p$가 Hermite임을 보이려면 부분적분을 한 번 한다. 파동함수가 먼 곳에서 0이라 경계항이 0이고, 부분적분에서 바뀐 부호를 $i$의 켤레가 되돌린다([[선형 연산자와 자기수반 연산자]]).
- **$\hat H$**: $\hat x^2$과 $\hat p^2$도 Hermite이므로
  $$
  \hat H=\frac{\hat p^2}{2m}+V(\hat x)
  $$
  가 Hermite이다. [[정상상태]]에서 일단 받아들였던 "$E$는 실수"가 여기서 나온다.
- **사다리 연산자**:
  $$
  (a_+)^\dagger=a_-
  $$
  이다. $a_+$는 자기 수반과 달라서 Hermite가 아니고, 그래서 관측량이 아니다. [[조화진동자의 에너지 준위]]에서 쓴
  $$
  \int f^*(a_+g)\,dx=\int(a_-f)^*g\,dx
  $$
  가 바로 이 수반 관계이다.
- **행렬로 보면**: 수반 연산자의 행렬은 원래 행렬을 전치하고 켤레를 취한 것이다.
  $$
  (\Omega^\dagger)_{ij}=\Omega_{ji}^*
  $$
  Hermite 행렬은 대각 성분이 실수이고, 대각선 맞은편 성분끼리 켤레이다([[수반, 유니터리, Hermite 행렬]]). [[Pauli 행렬]]이 그 예이다.
- **고유값은 실수**: $\hat\Omega|\omega\rangle=\omega|\omega\rangle$의 양쪽에 $\langle\omega|$를 곱하고 켤레와 견주면
  $$
  (\omega-\omega^*)\langle\omega|\omega\rangle=0
  $$
  이 나온다. $\langle\omega|\omega\rangle\ne0$이므로 $\omega$는 실수이다.
- **고유벡터는 직교**: 고유값이 $\omega\ne\omega'$인 두 고유벡터에 대해
  $$
  (\omega-\omega')\langle\omega'|\omega\rangle=0
  $$
  이 성립한다. $\omega\ne\omega'$이므로 두 벡터의 내적이 0이다.
- **뜻**: 물리량을 잰 값은 고유값 가운데 하나이므로 고유값은 실수여야 한다. 또 고유벡터들이 직교하는 기저가 되어 주어야 확률 $|c_n|^2$을 말할 수 있다([[전개 계수와 에너지 측정]]).
- **쓰이는 곳**: 두 Hermite 연산자가 교환하면 고유벡터를 함께 고를 수 있다([[교환하면 고유벡터를 공유한다]]).
- **양자정보에서**: 모든 상태에서 기댓값이 실수이면 Hermite라는 사실로 측정 연산자 $\Pi_m$이 Hermite임을 보인다([[POVM]]).

## 생각 흐름

> [!quote] 내 필기에서 (수업 필기 62쪽)
> Hermitian ; $\hat\Omega=\hat\Omega^\dagger$ → $\Omega_{ij}=\Omega_{ji}^*$
>
> Diagonal은 실수
>
> off-Diagonal은 서로 Complex Conjugate.
>
> ![[qm1_b62_diag.jpg]]

> [!quote] 내 필기에서 (수업 필기 62쪽)
> \* Eigen Value Problem
>
> 크기만 바뀔. 방향은 유지.
>
> Therefore if $\hat\Omega^\dagger=\hat\Omega$, eigenvalue $\omega$ real
>
> if $\omega\ne\omega'$, $|\omega\rangle$ & $|\omega'\rangle$ : orthogonal
>
> ![[qm1_b62_eigen.jpg]]

**지금 정리**: 무한 우물과 조화진동자에서 하나하나 적분해서 확인했던 직교성이 $\hat H$가 Hermite라는 사실 하나에서 한꺼번에 나온다. 에너지가 실수라는 것도 같은 사실에서 나온다.

**함께 볼 노트**: [[상태 벡터와 Hilbert 공간]] · [[Dirac 표기법]] · [[선형 연산자와 자기수반 연산자]] · [[수반, 유니터리, Hermite 행렬]] · [[교환하면 고유벡터를 공유한다]]

출처: 수업 필기 57–59, 61–63쪽

---

**6 형식론** 3/3 · 앞: [[Dirac 표기법]] · 다음: [[각운동량 교환관계]]
