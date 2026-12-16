---
title: "Rayleigh 분해능"
tags:
  - 현대광학/회절
---

> [!abstract] 요지
> 렌즈는 점 하나를 점이 아니라 Airy 원판으로 맺는다. 두 점의 원판이 겹치면 구분할 수 없고, 한 점의 가운데가 다른 점의 첫 어두운 고리에 올 때를 겨우 구분되는 한계로 삼는다(Rayleigh 기준).

$$
\Delta l_{\min}=1.22\frac{f\lambda}{D},\qquad(\Delta\varphi)_{\min}=1.22\frac{\lambda}{D}
$$

- **왜 한계가 있나**: 렌즈 지름 $D$가 무한대면 $q_1\to0$이라 진짜 점이 맺히고 아무리 가까워도 구분된다. 실제로는 [[원형 구멍과 Airy 원판]]의 원판 크기만큼 퍼진다.
- **세 경우**: 원판이 충분히 떨어지면 뚜렷이 구분된다. Rayleigh 기준에서는 두 봉우리 사이가 살짝 패여 둘임을 안다. 더 가까우면 한 덩어리로 보인다.
- **각도로 쓰면**: $\Delta l_{\min}=f(\Delta\varphi)_{\min}$이라 각도에는 $f$가 없다. 렌즈 중심을 지나는 광선은 꺾이지 않으므로 렌즈 앞쪽(물체 쪽)의 각도도 같다.
- **예 (Hecht 예제 10.7)**: 지름 40 mm 렌즈, 550 nm, 1000광년 떨어진 두 별이 겨우 분해되면 $(\Delta\varphi)_{\min}=1.22\times\frac{550\text{ nm}}{40\text{ mm}}=1.68\times10^{-5}$ rad이다. 두 별의 간격은 $\Delta L=L(\Delta\varphi)_{\min}\approx0.017$광년이다.

![[rayleigh_ex107.svg]]
*예제 10.7: 상 쪽에서 정한 각도 $\Delta\varphi$를 렌즈 중심의 맞꼭지각으로 별 쪽에 옮긴다. $\Delta l=f\Delta\varphi$는 초점면의 간격, $\Delta L=L\Delta\varphi$는 별 사이 간격이다.*

<iframe src="../../widgets/airy.htm" title="두 점의 Airy 무늬 간격을 바꾸며 Rayleigh 기준을 보는 그림" width="100%" height="370" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: 두 점 사이 간격을 $q_1$ 단위로 바꾸면 합친 세기의 가운데 패임이 생기고 사라진다.*

## 생각 흐름

> [!question] 걸렸던 곳
> 렌즈 초점면의 Airy 무늬 자체가 Rayleigh 기준이 되는 것인가.
> → 그렇다. Airy 원판의 반지름 $q_1$이 곧 두 상이 겨우 구분되는 최소 간격 $\Delta l_{\min}$이다. 기준은 "한쪽 가운데가 다른 쪽 첫 어두운 고리에"이다.

> [!question] 걸렸던 곳
> 강의의 소문자 $\Delta l$과 문제의 대문자 $\Delta L$은 다른 것인가. 왜 $f$ 대신 $L$을 곱하나.
> → 다르다. $\Delta l$은 초점면(상 쪽)에서 두 상의 간격이고, $\Delta L$은 별(물체 쪽)의 간격이다. 둘 다 같은 각 $\Delta\varphi$에서 나온다. $L$은 $f$를 바꿔 넣은 것이 아니라 렌즈 반대편 삼각형의 변이다.

**함께 볼 노트**: [[원형 구멍과 Airy 원판]] · [[횡배율과 상]]

![[opt_ch10-3_3800.jpg]]
*강의 판서 (Ch.10 회절 ③, 38:00–59:00): 렌즈의 위상과 초점면의 무늬, Rayleigh 기준*

![[opt_ch10-3_5900.jpg]]
*강의 판서 (Ch.10 회절 ③, 59:00–67:30): 예제 10.7 풀이*

출처: 인강 판서, Hecht 10.2.6

---

**8 회절** 4/4 · 앞: [[원형 구멍과 Airy 원판]] · 다음: [[현대광학 지도]]
