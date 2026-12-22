---
title: "van der Waals 기체"
tags:
  - 열및통계물리학/열역학
---

> [!abstract] 요지
> 분자 사이의 반발은 움직일 수 있는 부피를 $v-b$로 줄이고, 인력은 압력을 $a/v^2$만큼 낮춘다.

$$
\left(p+\frac{a}{v^2}\right)(v-b)=RT\quad\Rightarrow\quad B_2=b'-\frac{a'}{k_BT},\quad B_k=b'^{\,k-1}\ (k\ge3)
$$

- **비리얼 꼴로 펼치기**:
  $$
  \frac{1}{v-b}=\frac1v\sum_n(b/v)^n
  $$
  의 등비급수를 쓰고 $\rho=N_A/v$로 바꾼다. 여기서
  $$
  b'=b/N_A,\qquad a'=a/N_A^2
  $$
- **계수의 뜻**: $B_2$에서만 반발과 인력이 경쟁한다. 그 뒤의 계수는 모두 반발에서 나온다.
- **두 온도**: $B_2=0$인 Boyle 온도는
  $$
  k_BT_B=a'/b'
  $$
  역전 온도는 그 두 배인
  $$
  k_BT_i=2a'/b'
  $$
- **Joule–Thomson 계수**:
  $$
  \mu_{JT}=\frac{N}{C_p}\left(\frac{2a'}{k_BT}-b'\right)
  $$
  이므로 $T\lt T_i$에서 식는다.

> [!question] 걸렸던 곳
> $T_i$의 $i$를 초기(initial)로 읽었다.
> → 역전(inversion)이다. 식는 쪽은 $T\lt T_i$이다.

**함께 볼 노트**: [[비리얼 전개]] · [[Joule–Thomson 과정]]

![[p51_vdw_virial.jpg]]
*필기 51쪽*

출처: 필기 44쪽, 51–52쪽

---

**2 열역학** 13/13 · 앞: [[비리얼 전개]] · 다음: [[정준 앙상블]]
