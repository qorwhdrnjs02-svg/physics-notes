---
title: "일반 j 상자성"
tags:
  - 열및통계물리학/정준
---

> [!abstract] 요지
> 일반 $j$ 상자성은 각운동량이 $j$인 원자들이 자기장 속에서 보이는 상자성이다. 각운동량이 $j$인 원자는 $m_j=-j,\dots,j$로 구별되는 $2j+1$개의 상태를 갖는다. 그래서 원자 하나의 분배함수는 항이 $2j+1$개인 등비급수의 합이다.

$$
Z_1=\sum_{m=-j}^{j}e^{mx}=\frac{\sinh[(j+\frac12)x]}{\sinh(x/2)},\qquad x=\beta g\mu_BB
$$

- **등비급수**: 이 급수의 첫째항은 $e^{-jx}$, 공비는 $e^x$, 항의 수는 $2j+1$이다. 이 값을 등비급수의 합 공식에 넣은 뒤 **분자와 분모에 $e^{-x/2}$를 곱하면** 분배함수가 $\sinh$의 비가 된다.
- **평균 자기모멘트**: $\ln Z_1$을 $\beta B$로 미분하면 자기모멘트의 평균이 나온다.
  $$
  \langle\mu_z\rangle=\partial\ln Z_1/\partial(\beta B)=g\mu_Bj\,B_j(x)
  $$
  로그를 미분하면 평균이 나오는 까닭은 [[로그를 미분하면 평균]] 노트에 있다.
- **Brillouin 함수**: 위 식의 $B_j(x)$를 Brillouin 함수라고 한다.
  $$
  B_j(x)=\frac1j\left[(j+\frac12)\coth\left((j+\frac12)x\right)-\frac12\coth\frac x2\right]
  $$
  $x$가 작으면 $B_j(x)$는 $\frac{j+1}{3}x$에 가깝고, $x$가 크면 1에 가까워진다.
- **검산**: $j=\frac12$을 넣으면 분배함수가 $2\cosh\frac x2$가 되어 [[스핀 ½ 상자성]]의 결과와 같다. $j=1$을 넣으면 분배함수가 $1+2\cosh x$가 된다.
- **극한과 자화율**: $j\to\infty$로 보내면 이 모형은 [[고전 자기모멘트]]가 된다. 자기장이 약할 때 이 모형의 자화율은 [[Curie 법칙]]을 따른다.
- **양자수의 출처**: 양자수 $j$, $m_j$와 Landé $g$ 인자는 [[각운동량의 양자화]]에서 나온다.

<iframe src="../../widgets/brillouin.htm" title="Brillouin 함수를 직접 움직여 보는 그림" width="100%" height="440" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: $j$를 키우면 준위가 촘촘해지고 곡선이 고전 극한에 가까워진다.*

> [!question] 걸렸던 곳
> "왜 $\beta B$로 미분하는가?"
> → Boltzmann 인자의 지수가 $(\beta B)\times\mu_z$ 꼴이라서, $\beta B$로 미분하면 $\mu_z$가 내려온다. 미분 앞의 부호가 $+$인 것도 지수의 부호가 $+$이기 때문이다.

![[p79_notation.jpg]]
*표기 정리 (필기 79쪽)*

출처: 필기 78–81쪽

---

**3 정준** 9/13 · 앞: [[양자 조화진동자]] · 다음: [[고전 자기모멘트]]
