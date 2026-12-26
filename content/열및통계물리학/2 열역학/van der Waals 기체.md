---
title: "van der Waals 기체"
tags:
  - 열및통계물리학/열역학
---

> [!abstract] 요지
> van der Waals 기체는 이상기체에 분자 사이의 반발력과 인력을 더한 기체 모형이다. 분자 사이의 반발력은 분자가 움직일 수 있는 부피를 $v-b$로 줄이고, 분자 사이의 인력은 압력을 $a/v^2$만큼 낮춘다.

$$
\left(p+\frac{a}{v^2}\right)(v-b)=RT\quad\Rightarrow\quad B_2=b'-\frac{a'}{k_BT},\quad B_k=b'^{\,k-1}\ (k\ge3)
$$

- **비리얼 꼴로 펼치기**: 상태방정식의 $1/(v-b)$를 등비급수
  $$
  \frac{1}{v-b}=\frac1v\sum_n(b/v)^n
  $$
  로 펼치고, $v$를 $\rho=N_A/v$로 바꾸어 쓴다. 이때 분자 하나에 대한 상수를 다음과 같이 정한다.
  $$
  b'=b/N_A,\qquad a'=a/N_A^2
  $$
- **계수의 뜻**: 반발력과 인력이 경쟁하는 계수는 $B_2$뿐이다. $B_3$부터의 계수는 모두 반발력에서만 나온다.
- **두 온도**: $B_2=0$이 되는 온도를 Boyle 온도라고 하고, 그 값은
  $$
  k_BT_B=a'/b'
  $$
  이다. $\mu_{JT}=0$이 되는 역전 온도는 Boyle 온도의 두 배이다.
  $$
  k_BT_i=2a'/b'
  $$
- **Joule–Thomson 계수**: van der Waals 기체의 Joule–Thomson 계수는
  $$
  \mu_{JT}=\frac{N}{C_p}\left(\frac{2a'}{k_BT}-b'\right)
  $$
  이다. $T\lt T_i$이면 이 계수가 양수이므로, 기체는 마개를 지나면서 식는다.

> [!question] 걸렸던 곳
> $T_i$의 $i$를 초기(initial)로 읽었다.
> → $i$는 역전(inversion)을 뜻한다. 기체는 온도가 역전 온도보다 낮을 때($T\lt T_i$) 식는다.

**함께 볼 노트**: [[비리얼 전개]] · [[Joule–Thomson 과정]]

![[p51_vdw_virial.jpg]]
*필기 51쪽*

출처: 필기 44쪽, 51–52쪽

---

**2 열역학** 13/13 · 앞: [[비리얼 전개]] · 다음: [[정준 앙상블]]
