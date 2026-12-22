---
title: "일반 j 상자성"
tags:
  - 열및통계물리학/정준
---

> [!abstract] 요지
> 각운동량이 $j$인 원자는 $m_j=-j,\dots,j$의 $2j+1$개 상태를 갖는다. 분배함수는 유한 등비급수의 합이다.

$$
Z_1=\sum_{m=-j}^{j}e^{mx}=\frac{\sinh[(j+\frac12)x]}{\sinh(x/2)},\qquad x=\beta g\mu_BB
$$

- **등비급수**: 첫째항 $e^{-jx}$, 공비 $e^x$, 항의 수 $2j+1$이다. 합의 공식에 넣은 뒤 **분자와 분모에 $e^{-x/2}$를 곱하면** $\sinh$의 비가 된다.
- **평균 자기모멘트**:
  $$
  \langle\mu_z\rangle=\partial\ln Z_1/\partial(\beta B)=g\mu_Bj\,B_j(x)
  $$
  미분하는 까닭은 [[로그를 미분하면 평균]] 노트에 있다.
- **Brillouin 함수**:
  $$
  B_j(x)=\frac1j\left[(j+\frac12)\coth\left((j+\frac12)x\right)-\frac12\coth\frac x2\right]
  $$
  $x$가 작으면 $\frac{j+1}{3}x$이고, 크면 1이다.
- **검산**: $j=\frac12$이면 $2\cosh\frac x2$로 [[스핀 ½ 상자성]]과 같다. $j=1$이면 $1+2\cosh x$이다.
- **극한과 자화율**: $j\to\infty$이면 [[고전 자기모멘트]]가 되고, 자화율은 [[Curie 법칙]]을 따른다.
- **양자수의 출처**: $j$, $m_j$, Landé $g$ 인자는 [[각운동량의 양자화]]에서 나온다.

<iframe src="../../widgets/brillouin.htm" title="Brillouin 함수를 직접 움직여 보는 그림" width="100%" height="440" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: $j$를 키우면 준위가 촘촘해지고 곡선이 고전 극한에 가까워진다.*

> [!question] 걸렸던 곳
> "왜 $\beta B$로 미분하는가?"
> → 지수가 $(\beta B)\times\mu_z$ 꼴이기 때문이다. 부호가 $+$인 것도 지수에서 온다.

![[p79_notation.jpg]]
*표기 정리 (필기 79쪽)*

출처: 필기 78–81쪽

---

**3 정준** 9/13 · 앞: [[양자 조화진동자]] · 다음: [[고전 자기모멘트]]
