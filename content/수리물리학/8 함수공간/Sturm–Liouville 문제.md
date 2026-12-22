---
title: "Sturm–Liouville 문제"
tags:
  - 수리물리학/함수공간
---

> [!abstract] 요지
> 2계 선형 미분 연산자
> $$
> L=-(p_0\partial^2+p_1\partial+p_2)
> $$
> 는 $p_0'=p_1$이면 $-\partial(p_0\partial)-p_2$ 꼴이 되고, 경계항이 사라지면 자기수반이다(Sturm–Liouville). 그러면 고유함수가 직교하는 완비 기저가 되고, Legendre, Hermite, Laguerre 같은 특수함수가 모두 이 틀에서 나온다.

$$
Lf=-\big(p_0f'\big)'-p_2f=\lambda f,\qquad \Big[p_0\big(\bar f'g-\bar fg'\big)\Big]_a^b=0
$$

- **언제 꺼내나**: 변수분리로 얻은 2계 상미분방정식의 해를 기저로 써서 전개하고 싶을 때, 그 해들이 서로 직교하는지 미리 알고 싶을 때이다.
- **쓰는 순서**:
  1. 식을
     $$
     -(p_0\partial^2+p_1\partial+p_2)f=\lambda f
     $$
     로 정리한다.
  2. $p_0'=p_1$인지 본다. 아니면 무게 함수 $w$를 곱한다.
  3. 경계항 $[p_0(\bar f'g-\bar fg')]_a^b$가 경계 조건으로 사라지는지 본다.
  4. 고유함수의 직교, 완비를 쓰고, 전개 계수는 내적으로 구한다.
- **무게 함수**: $p_0'\ne p_1$이면
  $$
  w=\frac1{p_0}\exp\!\int\frac{p_1}{p_0}dx
  $$
  를 곱해
  $$
  (pf')'+(q+\lambda w)f=0
  $$
  꼴로 만든다. 이때 직교는
  $$
  \int\bar f_nf_m\,w\,dx=0
  $$
  ([[함수공간과 내적]]의 무게 함수).
- **경계항이 저절로 사라지는 경우**: $p_0$가 양 끝에서 0이면 경계 조건을 따로 주지 않아도 된다. Legendre 방정식의 $1-x^2$가 그렇다([[Legendre 다항식]]).
- **가장 간단한 예**: $L=-\partial_x^2$, $f(0)=f(L)=0$이면
  $$
  f_k=\sqrt{2/L}\,\sin(k\pi x/L),\qquad \lambda_k=(k\pi/L)^2
  $$
  $\lambda\le0$인 경우는 경계 조건에서 $f=0$만 남는다.
- **특수함수 표**: 강의자료의 표에서 확인한 것만 적는다.

| 함수 | $p(x)$ | $q(x)$ | 고유값 | $w(x)$ | 구간 |
| --- | --- | --- | --- | --- | --- |
| Legendre $P_\ell$ | $1-x^2$ | $0$ | $\ell(\ell+1)$ | $1$ | $[-1,1]$ |
| 연관 Legendre $P_\ell^m$ | $1-x^2$ | $-\frac{m^2}{1-x^2}$ | $\ell(\ell+1)$ | $1$ | $[-1,1]$ |
| Hermite $H_n$ | $e^{-x^2}$ | $0$ | $2n$ | $e^{-x^2}$ | $(-\infty,\infty)$ |
| Laguerre $L_n$ | $xe^{-x}$ | $0$ | $n$ | $e^{-x}$ | $[0,\infty)$ |

- **검산**: 상자 고유함수는
  $$
  \frac2L\int_0^L\sin\frac{k\pi x}L\sin\frac{k'\pi x}Ldx=\delta_{kk'}
  $$
  무게 함수를 빼먹으면 Hermite, Laguerre의 직교가 맞지 않는다.
- **다른 과목에서**: 조화진동자의 Schrödinger 방정식을
  $$
  z=\sqrt{m\omega/\hbar}\,x
  $$
  로 바꾸면 Hermite 방정식이 되고, 고유값 $2n$이 에너지 $\hbar\omega(n+\frac12)$가 된다(2학기 문제집 5-5). [[양자 조화진동자]]의 계단 간격 $\hbar\omega$가 여기서 나온다.

## 생각 흐름

> [!quote] 내 필기에서 (함수공간 자료 28쪽)
> 앞서 Hermitian Linear Operator가 그렇듯, Sturm-Liouville equation 역시 다음을 만족해야 한다
>
> 1. eigen Value가 Real (실수) 이고
> 2. 서로 다른 고유값 $f_n$, $f_{n'}$은 orthogonal → $\langle f_n,f_{n'}\rangle=0$ (if $\lambda_n\ne\lambda_{n'}$)
> 3. 모든 고유함수 $f_n$의 집합은 Complete를 갖는다.
>
> → 이 조건들이 앞으로 다양한 미분방정식을 풀 때 이 고유함수들을 기저 (basis)로 사용할 수 있는 근거가 된다.
>
> ![[mp2_f4p28_sl_basis.jpg]]

**지금 정리**: (2번은 "서로 다른 고유값에 대한 고유함수 $f_n$, $f_{n'}$"이다. 3번은 "완비 집합을 이룬다"이다.) 특수함수마다 직교를 따로 증명할 필요가 없다. 식이 Sturm–Liouville 꼴이고 경계항이 사라진다는 것만 보이면 세 성질이 한꺼번에 따라온다.

**문제에서 쓰인 모양**: 상자 속 입자에서 $\lambda$의 부호를 셋으로 나누어 경계 조건 맞추기 (함수공간 자료 필기 29쪽, 2학기 문제집 4-4). 무게 함수를 곱해 일반화된 Sturm–Liouville 꼴로 바꾸기 (4-8).

**함께 볼 노트**: [[선형 연산자와 자기수반 연산자]] · [[Legendre 다항식]] · [[변수분리]] · [[결합 진동과 정규 모드]] · [[변수분리와 Helmholtz 방정식]] · [[조화진동자의 급수 풀이]] · [[Legendre 방정식의 급수해]]

출처: 강의자료 2학기 3장 3.2.4절, 표 3.1 · 함수공간 자료 필기 28–29쪽 · 2학기 문제집 4 풀이 (함수공간 자료 30–50쪽)

---

**8 함수공간** 5/7 · 앞: [[선형 연산자와 자기수반 연산자]] · 다음: [[Legendre 다항식]]
