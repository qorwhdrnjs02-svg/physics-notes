---
title: "Legendre 다항식"
tags:
  - 수리물리학/함수공간
---

> [!abstract] 요지
> Legendre 다항식(Legendre polynomials) $P_\ell$은 Legendre 방정식의 해 가운데 $x=\pm1$에서 유한한 다항식 해이다. Legendre 방정식
> $$
> -\big((1-x^2)P'\big)'=\lambda P
> $$
> 를 $[-1,1]$에서 급수로 풀면, 급수가 유한한 항에서 끊겨야 해가 $x=\pm1$에서 유한하다. 급수가 끊길 조건은
> $$
> \lambda=\ell(\ell+1)
> $$
> 이다. $P_\ell$은 Rodrigues 공식과 생성함수로도 얻는다.

$$
P_\ell(x)=\frac{1}{2^\ell\,\ell!}\frac{d^\ell}{dx^\ell}(x^2-1)^\ell,\qquad \int_{-1}^{1}P_\ell P_{\ell'}\,dx=\frac{2}{2\ell+1}\,\delta_{\ell\ell'},\qquad \frac{1}{\sqrt{1-2xt+t^2}}=\sum_{\ell}P_\ell(x)\,t^\ell
$$

- **언제 꺼내나**: 축대칭 문제($\phi$와 무관한 문제)의 $\theta$ 방향 해가 필요할 때, $1/|\vec r-\vec r'|$을 거듭제곱으로 전개할 때 Legendre 다항식을 쓴다. 이때 $x=\cos\theta$로 둔다.
- **급수가 끊기는 조건**: Legendre 방정식에
  $$
  P=\sum a_jx^j
  $$
  를 넣으면 다음 점화식을 얻는다.
  $$
  a_{j+2}=\frac{j(j+1)-\lambda}{(j+1)(j+2)}a_j
  $$
  급수가 끝없이 이어지면 해가 $x=\pm1$에서 발산한다. 그래서 급수는 어떤 $j=\ell$에서 끊겨야 하고, 고유값은 다음과 같다.
  $$
  \lambda=\ell(\ell+1)
  $$
- **처음 몇 개**:
  $$
  \begin{gathered}
  P_0=1\\[4pt]
  P_1=x\\[4pt]
  P_2=\frac12(3x^2-1)\\[4pt]
  P_3=\frac12(5x^3-3x)
  \end{gathered}
  $$
  $P_\ell(1)=1$이 되도록 크기를 맞춘다.
- **직교는 따로 증명하지 않아도 된다**: Legendre 방정식은 Sturm–Liouville 꼴이고, $p_0=1-x^2$가 양 끝에서 0이므로 경계항이 사라진다. 그래서 $\ell\ne\ell'$이면 $P_\ell$과 $P_{\ell'}$은 직교한다([[Sturm–Liouville 문제]]). $P_\ell$의 제곱을 적분한 값이 1이 아니라 $\frac2{2\ell+1}$인 것은 $P_\ell(1)=1$로 맞추었기 때문이다.
- **쓰는 순서 (규격화)**: Rodrigues 공식을 넣고 부분적분을 $\ell$번 한다. $(x^2-1)^\ell$을 $\ell$번보다 적게 미분한 것은 $\pm1$에서 0이므로 경계항은 모두 사라진다.
- **생성함수**: 생성함수를 쓰면
  $$
  |\vec r-\vec r'|^{-1}=\sum_\ell\frac{r_<^\ell}{r_>^{\ell+1}}P_\ell(\cos\gamma)
  $$
  로 점전하의 퍼텐셜을 전개한다.
- **검산**:
  $$
  P_\ell(1)=1,\qquad P_\ell(-x)=(-1)^\ell P_\ell(x)
  $$
- **다른 과목에서**: "급수가 끊겨야 해가 유한하다 → 고유값이 띄엄띄엄해진다"는 수소의 에너지 양자화와 똑같은 논리이다([[수소 원자의 에너지 준위]]). $m=0$인 구면조화함수는 $P_\ell(\cos\theta)$에 비례한다([[구면조화함수와 연관 Legendre 함수]]).

## 생각 흐름

강의 요약 필기(특수함수 자료 23–24쪽)에서 Legendre 방정식을 연산자의 고유값 문제로 적었다.

> [!quote] 내 필기에서 (특수함수 자료 23쪽)
> 연산자: $\hat A=-\frac{d}{dx}(1-x^2)\frac{d}{dx}$
>
> → $\hat AP_\ell=\lambda_\ell P_\ell$
>
> 로서 표기할 수 있고, 이때 변수분리법을 통해 Solution을 구하면 $P_\ell$을 Legendre Polynomials 라고 하고 일반항을 다음과 같이 쓸 수 있다
>
> ![[mp2_f5p23_legendre.jpg]]

**지금 정리**: (여기서 해를 구한 방법은 급수 풀이이다. 변수분리는 구면 Laplacian에서 이 식을 떼어 낼 때 쓴다.) Legendre 방정식을 먼저 고유값 문제 $\hat AP=\lambda P$로 적어 두면, 아래처럼 직교를 연산자의 성질로 바로 얻는다.

2학기 문제집 5-1은 Legendre 다항식이 서로 직교함을 보이는 문제이다.

> [!quote] 내 풀이에서 (2학기 문제집 5-1, 특수함수 자료 35쪽)
> → Legedre equation의 형태가
>
> $\hat AP_\ell(x)=\lambda P_\ell(x)$로, Linear equation의 형태인데,
>
> operator $\hat A$의 형태가 Hermitian operator의 기준격인 Sturm-Liouville equation의 형태이고
>
> 경계항에 대한 조건을 확인하기 위해
> $$
> \big[p_0(x)\big(\bar f'(x)g(x)-\bar f(x)g'(x)\big)\big]_a^b=0
> $$
> 이어야 하고.
>
> → $\big[(1-x^2)[\sim]\big]_{-1}^{1}=0$
>
> ∴ Legendre equation의 operator는 Hermitian이다.
>
> ![[mp2_f5p35_legendre_hermitian.jpg]]

**지금 정리**: 직교를 적분으로 직접 보일 수도 있지만(같은 문제의 앞부분), 연산자가 자기수반이라는 것만 보이면 직교가 바로 나온다. 경계 조건을 따로 주지 않았는데도 경계항이 사라지는 것은 $p_0=1-x^2$ 자체가 $\pm1$에서 0이기 때문이다.

**문제에서 쓰인 모양**: Rodrigues 공식과 부분적분으로 $\int P_\ell P_{\ell'}dx=\frac{2}{2\ell+1}\delta_{\ell\ell'}$ 구하기 (2학기 문제집 5-1). 생성함수가 Legendre 방정식을 만족함을 보이고 점전하의 퍼텐셜을 전개하기 (5-2).

**함께 볼 노트**: [[Sturm–Liouville 문제]] · [[구면조화함수와 연관 Legendre 함수]] · [[수소 원자의 에너지 준위]] · [[곡선좌표의 미분 연산]] · [[Poisson 방정식과 Green 함수]] · [[Bessel 함수]] · [[Legendre 방정식의 급수해]] · [[구좌표 Laplace 방정식]]

출처: 강의자료 2학기 3장 3.2.5절 · 특수함수 자료 필기 23–24쪽 · 2학기 문제집 5 풀이 (특수함수 자료 34–39쪽)

---

**8 함수공간** 6/7 · 앞: [[Sturm–Liouville 문제]] · 다음: [[구면조화함수와 연관 Legendre 함수]]
