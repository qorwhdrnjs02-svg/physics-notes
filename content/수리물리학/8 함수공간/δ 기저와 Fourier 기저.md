---
title: "δ 기저와 Fourier 기저"
tags:
  - 수리물리학/함수공간
---

> [!abstract] 요지
> δ 기저는 한 점에서만 값을 갖는 δ 함수들로 된 함수공간의 가장 단순한 기저이고, 이 기저에서 함수의 성분은 함숫값 그 자체이다. Fourier 기저는 평면파 $e^{ikx}/\sqrt L$로 된 기저이고, 이 기저에서 함수의 성분은 Fourier 계수이다. 완비성 관계(completeness relation)는 기저가 공간 전체를 덮는다는 조건이다.

$$
f(x)=\langle\delta_x,f\rangle,\qquad \psi_k(x)=\frac{e^{ikx}}{\sqrt L},\ k=\frac{2\pi n}{L},\qquad \sum_k\psi_k(x)\,\overline{\psi_k(y)}=\delta(x-y)\ \leftrightarrow\ \sum_i e_ie_i^{T}=1
$$

- **언제 꺼내나**: 같은 함수를 위치로도 파수로도 읽어야 할 때, 새로 고른 함수 묶음이 정말 기저인지 확인할 때 이 내용을 쓴다.
- **쓰는 순서**:
  1. 정규직교인지 확인한다:
     $$
     \langle\psi_k,\psi_{k'}\rangle=\delta_{kk'}
     $$
  2. 성분을 내적으로 구한다:
     $$
     f_k=\langle\psi_k,f\rangle
     $$
  3. 완비성 관계를 끼워 넣어
     $$
     f=\sum_k\psi_k\langle\psi_k,f\rangle
     $$
     가 원래 함수로 되돌아오는지 본다.
- **δ 기저**: 이산화한 공간에서 $\delta_i=Ne_i$로 두면
  $$
  f=\frac1N\sum_i\delta_if^i
  $$
  이다. $N\to\infty$에서 $\delta_i$는 $\delta_x$가 되고
  $$
  \langle\delta_x,\delta_y\rangle=\delta(x-y)
  $$
  이다([[δ 함수]]). 연속 기저에서는 내적이 1이나 0이 아니라 δ 함수인 것을 "정규직교"라고 한다.
- **Fourier 기저**: 주기 경계 $[0,L]$에서 $\psi_k$는 정규직교이다. $n\ne n'$이면 두 모드의 내적은
  $$
  e^{i2\pi(n'-n)}-1=0
  $$
  에 비례하므로 0이다. 이 기저에서의 성분 $f_k$가 [[Fourier 급수]]의 계수이다.
- **완비성 관계**: 유한 차원에서는 $e_ie_i^T$가 $e_i$ 방향의 정사영 행렬이고, 모든 방향의 정사영을 더하면 아무것도 버리지 않으므로 항등행렬이 된다([[정사영과 정규직교 기저]]). 함수공간에서는 $\delta(x-y)$가 항등행렬의 역할을 한다.
- **검산**: $\frac1L\sum_ke^{ik(x-y)}$는 $x=y$에서만 커지는 δ 함수열이다. $x\ne y$이면 더하는 항들의 위상이 고르게 퍼져 합이 0으로 간다.
- **다른 과목에서**: δ 기저와 Fourier 기저는 양자역학의 위치 기저와 운동량 기저에 해당한다. 상태 하나를 여러 기저로 나타내는 일은 [[같은 공간을 다르게 쪼갠다]]에서도 다룬다.

## 생각 흐름

> [!quote] 내 필기에서 (함수공간 자료 21쪽)
> 이 개념을 이해하고, Vector Space 에서 $e_i$로서 Standard basis를 사용했던 것처럼 $\delta_i=Ne_i$ 로서 Standard basis를 사용할 수 있는데, 다시말해 함수를 다음과 같이 쓸 수 있다는 말이다
>
> 이는 이산적인 $x$의 나열에 대해서 표현한 것이고, 앞서처럼 $N\to\infty$로 가면 $\delta_i=\delta_x$가 되는데,
>
> 즉 $\delta_i$: $i$번째 위치 $x_i$에 대응하는 이산적인 기저벡터, ex) $(0,N,0,0\cdots)$
>
> $\delta_x$: $x$ 위치에 대응하는 연속적인 기저함수
>
> ![[mp2_f4p21_delta_basis.jpg]]

**지금 정리**: δ 기저는 새로운 것이 아니라 표준 기저 $e_i$를 $N$배 한 것의 극한이다. 그래서 이 기저에서 읽은 성분이 함숫값 $f(x)$이다.

> [!quote] 내 필기에서 (함수공간 자료 24쪽)
> \* 새로운 기저는 Completeness relation을 만족해야 하고 이는 공간을 이루는 기저가 공간 안의 모든 함수 (혹은 벡터)를 표현 할 수 있어야 한다는 뜻이다
>
> 이는 기억 못하겠지만 Vector Space에서 다음을 의미한다
>
> → orthonormal한 basis에 대해 "Outer Product 의 결과를 모두 더한 것이 항상 항등행렬 I. 이다" (Outer Product ≠ Vector Product → 계산 결과 행렬 / 계산 결과 벡터)
>
> 같은 방식으로
> $$
> \langle\delta_x,\delta_y\rangle=\delta(x-y)=\cdots=\sum_k\psi_k(x)\overline{\psi_k(y)}
> $$
> (I에 대응, transposed에 대응)
>
> ![[mp2_f4p24_completeness.jpg]]

**지금 정리**: 외적 $e_ie_i^T$는 벡터가 아니라 행렬이고, 하나하나가 한 방향으로의 정사영이다. 그 합이 $1$이라는 것은 "빠진 방향이 없다"는 뜻이다. 함수공간에서는 $1$ 자리에 $\delta(x-y)$가, $e_i^T$ 자리에 켤레 $\overline{\psi_k(y)}$가 온다.

**문제에서 쓰인 모양**: 복소 함수공간에서 기저가 정규직교인지 확인 (2학기 문제집 4-2). 완비성 관계를 Fourier 기저로 확인 (4-5). Fourier 급수를 함수공간의 기저 전개로 다시 풀기 (4-7).

**함께 볼 노트**: [[함수공간과 내적]] · [[δ 함수]] · [[Fourier 급수]] · [[Fourier 변환]] · [[정사영과 정규직교 기저]] · [[같은 공간을 다르게 쪼갠다]] · [[파동 묶음]] · [[Dirac 표기법]]

출처: 강의자료 2학기 3장 3.2.1절 · 함수공간 자료 필기 21–24쪽 · 2학기 문제집 4 풀이 (함수공간 자료 30–50쪽)

---

**8 함수공간** 3/7 · 앞: [[함수공간과 내적]] · 다음: [[선형 연산자와 자기수반 연산자]]
