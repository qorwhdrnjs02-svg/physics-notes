---
title: "Fresnel 방정식"
tags:
  - 현대광학/전파
---

> [!abstract] 요지
> 경계면에서 반사, 투과되는 전기장의 비율은 편광에 따라 다르다. 전기장이 입사면에 수직인 TE(⊥)와, 자기장이 입사면에 수직인 TM(∥)에 경계조건을 따로 적용해 얻는다.

$$
r_\perp=-\frac{\sin(\theta_i-\theta_t)}{\sin(\theta_i+\theta_t)},\qquad r_\parallel=+\frac{\tan(\theta_i-\theta_t)}{\tan(\theta_i+\theta_t)}
$$

$$
t_\perp=+\frac{2\sin\theta_t\cos\theta_i}{\sin(\theta_i+\theta_t)},\qquad t_\parallel=+\frac{2\sin\theta_t\cos\theta_i}{\sin(\theta_i+\theta_t)\cos(\theta_i-\theta_t)}
$$

- **n으로 쓴 꼴**:
  $$
  r_\perp=\dfrac{n_i\cos\theta_i-n_t\cos\theta_t}{n_i\cos\theta_i+n_t\cos\theta_t},\qquad r_\parallel=\dfrac{n_t\cos\theta_i-n_i\cos\theta_t}{n_i\cos\theta_t+n_t\cos\theta_i}
  $$
  위의 꼴은 Snell 법칙으로 $n$을 없앤 것이다.
- **TE의 경계조건**: $\vec E$가 모두 접선 성분이라
  $$
  E_{0i}+E_{0r}=E_{0t}
  $$
  $\vec B$의 접선 성분에 $B=nE/c$를 넣은 것이 둘째 식이다.
- **TM의 경계조건**: $\vec B$가 모두 접선 성분이라
  $$
  n_iE_{0i}+n_iE_{0r}=n_tE_{0t}
  $$
  $\vec E$는 $\cos\theta$를 곱한 성분이 접선이다.
- **음수의 뜻**: $r<0$은 반사파의 부호가 뒤집힌다는 것, 곧 위상 $\pi$이다([[반사의 위상 변화]]).
- **예 (Hecht 예제 4.4)**: 진폭 1.0 V/m, 공기에서 30°로 유리(1.60)에 입사, 전기장이 입사면에 수직이면 TE이다. Snell로
  $$
  \theta_t=18.21°,\qquad r_\perp=-0.274
  $$
  이므로 반사 진폭은 $-0.27$ V/m이다.

**함께 볼 노트**: [[편광각과 전반사]] · [[반사율과 투과율]] · [[반사 법칙과 Snell 법칙]] · [[파동함수의 이음 조건]] · [[유전체의 경계 조건]] · [[Maxwell 방정식]]

![[opt_ch4-3_1300.jpg]]
*강의 판서 (Ch.4 빛의 전파 ③, 13:00–23:30): TE에서 $\vec E$와 $\vec B$의 방향*

![[opt_ch4-3_3615.jpg]]
*강의 판서 (Ch.4 빛의 전파 ③, 36:15–43:30): 예제 4.4 풀이*

출처: 인강 판서와 슬라이드, Hecht 4.6.2

---

**3 빛의 전파** 4/7 · 앞: [[Fermat 원리와 광학 경로 길이]] · 다음: [[편광각과 전반사]]
