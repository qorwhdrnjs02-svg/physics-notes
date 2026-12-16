---
title: "Legendre 방정식의 급수해"
tags:
  - 전기자기학/특수방법
---

> [!abstract] 요지
> 구좌표 Laplace 방정식의 각도 부분에서 나오는 Legendre 방정식의 해이다(Legendre polynomials). 급수해가 $\cos\theta=\pm1$에서 발산하지 않으려면 $l$이 0 또는 양의 정수여야 하고, 그때 급수가 끊겨 다항식이 된다.

$$
(1-x^2)y''-2xy'+l(l+1)y=0,\qquad
P_l(x)=\frac{1}{2^l\,l!}\left(\frac{d}{dx}\right)^l(x^2-1)^l,\qquad
\int_{-1}^{1}P_lP_{l'}\,dx=\frac{2}{2l+1}\delta_{ll'}
$$

- **처음 몇 개**: $P_0=1$, $P_1=x$, $P_2=\frac12(3x^2-1)$이다.
- **급수해**: $y=\sum a_nx^n$을 넣으면 $a_{n+2}=-\frac{(l-n)(l+n+1)}{(n+2)(n+1)}a_n$이다. 짝수 차수와 홀수 차수의 두 급수로 갈라진다.
- **끊기는 조건**: $n=l$에서 $a_{l+2}=0$이 되어 한쪽 급수가 다항식으로 끝난다. 다른 쪽은 $x=\pm1$에서 발산하므로 버린다.
- **생성 함수**: $\frac{1}{\sqrt{1-2xt+t^2}}=\sum_lt^lP_l(x)$이다(강의 Legendre 보충 자료). [[다중극 전개]]에서 $1/\eta$를 펼칠 때 그대로 나온다.
- **완비성과 직교성**: $[-1,1]$의 함수는 $P_l$로 전개되고, 계수는 위의 직교 관계로 뽑는다. [[구좌표 Laplace 방정식]]에서 쓴다.
- **연관 Legendre 함수**: $\phi$에도 의존하면 $P_l^m(x)=(1-x^2)^{|m|/2}\left(\frac{d}{dx}\right)^{|m|}P_l(x)$가 나온다(강의 보충 자료).
- **수리물리학에서**: 같은 방정식을 고유값 문제로 보고 직교성을 연산자의 성질에서 얻는 길은 [[Legendre 다항식]]과 [[Sturm–Liouville 문제]]에 있다. $\phi$까지 묶은 것은 [[구면조화함수와 연관 Legendre 함수]]이다.
- **수소 원자와 같은 구조**: [[수소 원자의 에너지 준위]]에서도 급수가 끝없이 이어지면 발산해서 끊겨야 했고, 그 조건이 $n$을 정수로 만들었다. 여기서는 같은 판단이 $l$을 정수로 만든다. 이 각도 방정식이 양자역학에서는 [[구면조화함수]] $Y_{lm}\propto P_l^m(\cos\theta)e^{im\phi}$의 $\theta$ 부분이다.

## 생각 흐름

> [!quote] 내 필기에서 (Sol3 47쪽)
> \* Legendre Polynomial을 설명하기 위한 페이지.
>
> → $y''+f(x)y'+g(x)y=0$ ↳ O.D.E에서 계수가 함수이면 어쩌지…? 앞서 배웠지만 일단 이렇게 솔루션을 세운다고 가정해보자.
>
> ![[em_s3p47_coeff.jpg]]

> [!quote] 내 필기에서 (Sol3 48쪽)
> 이렇게 equation의 해를 series의 형태로 구할 수 있지만 기본적으로 우리는 다음의 문제에 부딪힌다.
>
> 1. 우리가 구한 급수해가 항상 Taylor series에 의해 Closed Form으로 나타나지는 않을 것이다.
>
> 2. 하지만 급수해의 형태가 어떤 문제의 Solution의 유일한 해일 가능성이 존재한다.
>
> 3. 또 급수해를 구했다고 해서 항상 그 차수가 정수인 것이 아닐 수도 있다.
>
> 4. 그러나 어떤 방정식의 해가 $y=\sum a_nx^n$ 꼴로 표현하는 것이 가능하다면 (그리고 그것이 수렴한다면) 우리가 지금 배우는 방법은 그 해를 반드시 찾을 수 있음을 보증한다.
>
> ![[em_s3p48_series.jpg]]

> [!quote] 내 필기에서 (Sol3 49쪽)
> \* $x^2=1$이면 급수가 발산한다. 따라서 $x^2\lt1$ 이어야 한다.
>
> 그러나 중요한 점은 우리가 구한 급수해가 수렴해야지만 의미를 갖는다는 것이고,
>
> 우리는 위의 식에서의 x가 "$\cos\theta$" 등으로 계산되는 경우를 후에 자주 목격하게 될 것인데, 애석하게도, 이 경우에 $\cos\theta=\pm1$ 인 경우, 급수는 발산하기도 한다.
>
> 따라서 l 역시 조건이 필요한데 이 조건은 즉, 급수해가 물리적으로 의미를 가지기 위해서는 상수 l이 반드시 0 또는 양의 정수여야 한다.
>
> 이렇게 하면 두 급수 중 발산하는 무한급수해는 버리고, 유한한 항에서 종료되는 다항식을 얻을 수 있다. 이 특별한 다항식을 Legendre Polynomial 이라고 한다.
>
> ![[em_s3p49_legendre_integer.jpg]]

**지금 정리**: 발산하는 곳은 $\theta=0,\pi$, 곧 $z$축 위이다. 거기서도 전위는 유한해야 하므로 급수가 끊겨야 하고, 그 조건이 $l=0,1,2,\dots$이다.

> [!quote] 내 필기에서 (Sol3 52쪽)
> → Legendre Polynomial 역시 functional basis 이므로 $P_l(x)$
>
> - A complete set of functions
> - Orthogonality Condition $\int_{-1}^{+1}P_l(x)P_{l'}(x)dx$ = 0 (if $l\ne l'$), $\frac{2}{2l+1}$ (if $l=l'$)
>
> 정규화 상수가 "$\frac{2}{2l+1}$"
>
> \* Legendre differential E.Q의 Solution을 Series solution으로 구했을 때, Convergent Condition이 $|x|\le1$ 일 때
>
> ![[em_s3p52_orthogonal.jpg]]

**함께 볼 노트**: [[직교좌표의 변수분리]] · [[구좌표 Laplace 방정식]] · [[Legendre 다항식]] · [[자기 쌍극자]]

출처: 강의 자료 Legendre Functions 보충, 풀이 노트 Sol3 47–52쪽

---

**3 특수한 방법** 5/7 · 앞: [[직교좌표의 변수분리]] · 다음: [[구좌표 Laplace 방정식]]
