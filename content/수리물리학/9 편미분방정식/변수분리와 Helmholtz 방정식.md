---
title: "변수분리와 Helmholtz 방정식"
tags:
  - 수리물리학/편미분방정식
---

> [!abstract] 요지
> Helmholtz 방정식(Helmholtz equation)은 파동 방정식과 확산 방정식을 변수분리할 때 나오는 공간 부분의 식이다. 해를 공간 함수와 시간 함수의 곱으로 두면, 두 방정식의 공간 부분은 모두
> $$
> -\nabla^2\Psi=k^2\Psi
> $$
> 가 된다. Helmholtz 방정식은 자기수반 연산자 $-\nabla^2$의 고유값 문제이므로, 그 고유함수가 일반해를 전개하는 기저가 된다.

$$
\Phi(\vec r,t)=\Psi(\vec r)\,T(t),\qquad -\nabla^2\Psi=k^2\Psi,\qquad \text{파동: }T=Ae^{-i\omega t}+Be^{i\omega t},\ \omega=ck,\qquad \text{확산: }T=Ae^{-\alpha k^2t}
$$

- **언제 꺼내나**: 시간이 들어간 선형 편미분방정식에서, 영역이 상자나 구처럼 좌표와 잘 맞는 모양일 때 변수분리를 쓴다. 영역의 대칭에 맞는 좌표를 고른다([[좌표 기저와 국소 기저]]).
- **쓰는 순서**:
  1. 곱 꼴을 넣고 양변을 $\Psi T$로 나눈다.
  2. 한쪽은 $\vec r$만의 함수이고 다른 쪽은 $t$만의 함수이므로, 두 쪽은 모두 같은 상수 $-k^2$이다.
  3. 공간 부분을 다시 좌표마다 떼어 낸다.
  4. 경계 조건으로 허용되는 $k$를 고르고, 모든 해를 겹친다([[경계 조건과 고유함수 전개]]).
- **Cartesian 좌표**: $\Psi=X(x)Y(y)Z(z)$이면
  $$
  \begin{gathered}
  \frac{X''}{X}=-\alpha^2\\[4pt]
  \frac{Y''}{Y}=-\beta^2\\[4pt]
  \frac{Z''}{Z}=-\gamma^2\\[4pt]
  \alpha^2+\beta^2+\gamma^2=k^2
  \end{gathered}
  $$
  분리 상수가 허수이면 그 방향으로는 진동 대신 지수적으로 줄어든다.
- **구면좌표**: $\Psi=R(r)f(\theta,\phi)$이면 각도 부분은 [[구면조화함수와 연관 Legendre 함수]]의 식과 같고, 분리 상수는
  $$
  \lambda=\ell(\ell+1)
  $$
  이다. 지름 부분
  $$
  \frac{d}{dr}(r^2R')+[k^2r^2-\ell(\ell+1)]R=0
  $$
  은 구면 Bessel 방정식이고, 해는 $j_\ell(kr)$, $n_\ell(kr)$이다([[Bessel 함수]]).
- **Laplace 방정식**: Laplace 방정식은 Helmholtz 방정식에서 $k=0$인 경우이다.
- **기저라는 관점**: 분리해서 얻은 함수 하나하나가 고유함수이고, 계수 $A$, $B$, …는 그 기저에서의 성분이다. 그래서 일반해는 고유함수의 선형 결합이다.
- **검산**: 분리 상수의 부호를 정했으면 경계 조건과 맞는지 본다. 양 끝에서 0이 되어야 하는 방향은 진동하는 해여야 한다.
- **다른 과목에서**: 수소 원자에서도 $\psi=R(r)Y_{lm}$로 두어 지름 부분과 각도 부분을 분리한다([[지름 방정식]]). 이 분리는 [[변수분리]]와 [[중력장 속 기체]]에서 상미분방정식의 두 변수를 양쪽으로 나누어 적분한 것과 이름은 같지만, 함수를 곱으로 두고 "한쪽이 상수여야 한다"는 논리를 쓴다.

## 생각 흐름

> [!quote] 내 필기에서 (특수함수 자료 31쪽)
> \* 위에서 언급한 Helmholtz equation이 중요한데,
>
> $$
> -\nabla^2\psi(\vec r)=k^2\psi(\vec r)
> $$
> 은 선형대수학의 고유값-고유벡터의 형태와 동일하다
>
> 이는 Diffusion equation에서도 마찬가지이며
>
> 이들 식은 모두 Sturm-Louville equation의 형태로 고칠 수 있고 그말인 즉슨 해당 Linear operator들이 Hermition operator라는 뜻이며, 이들의 eigen function은 basis로 활용 가능하다는 말이다.
>
> ※ Linear operator가 Hermitian일 조건
>
> ① 이 방정식이 Sturm-Louville 형태를 만족하는가 (즉, $\hat L=-\frac{d}{dx}\left(P_0(x)\frac{d}{dx}\right)-P_2(x)$의 형태인가)
>
> ② 주어진 경계조건에서 경계항이 사라지는가 (구간 끝에서 0이 되거나 주기함수인가)
>
> ![[mp2_f5p31_helmholtz_basis.jpg]]

**지금 정리**: (Sturm–Liouville, Hermitian이 맞는 철자이다.) 강의자료 3장(함수공간)의 내용은 4장(편미분방정식)의 이 단계에서 쓰인다. 분리해서 나온 식마다 [[Sturm–Liouville 문제]]의 두 조건을 확인하면, 그 해들로 전개해도 된다는 것이 보장된다.

**함께 볼 노트**: [[변수분리]] · [[Sturm–Liouville 문제]] · [[곡선좌표의 미분 연산]] · [[구면조화함수와 연관 Legendre 함수]] · [[Bessel 함수]] · [[지름 방정식]] · [[시간에 무관한 Schrödinger 방정식]]

출처: 강의자료 2학기 4장 4.2.1–4.2.2절 · 특수함수 자료 필기 30–32쪽

---

**9 편미분방정식** 4/7 · 앞: [[확산 방정식과 Fourier 변환]] · 다음: [[경계 조건과 고유함수 전개]]
