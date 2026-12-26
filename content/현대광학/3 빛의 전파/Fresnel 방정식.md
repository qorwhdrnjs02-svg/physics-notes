---
title: "Fresnel 방정식"
tags:
  - 현대광학/전파
---

> [!abstract] 요지
> Fresnel 방정식은 경계면에서 반사되고 투과되는 전기장의 비율을 나타내는 식이다. 이 비율은 편광에 따라 다르다. 그래서 전기장이 입사면에 수직인 TE(⊥)와 자기장이 입사면에 수직인 TM(∥)에 경계조건을 따로 적용해 식을 얻는다.

$$
r_\perp=-\frac{\sin(\theta_i-\theta_t)}{\sin(\theta_i+\theta_t)},\qquad r_\parallel=+\frac{\tan(\theta_i-\theta_t)}{\tan(\theta_i+\theta_t)}
$$

$$
t_\perp=+\frac{2\sin\theta_t\cos\theta_i}{\sin(\theta_i+\theta_t)},\qquad t_\parallel=+\frac{2\sin\theta_t\cos\theta_i}{\sin(\theta_i+\theta_t)\cos(\theta_i-\theta_t)}
$$

- **n으로 쓴 꼴**: 반사 계수를 굴절률로 쓰면 다음과 같다.
  $$
  r_\perp=\dfrac{n_i\cos\theta_i-n_t\cos\theta_t}{n_i\cos\theta_i+n_t\cos\theta_t},\qquad r_\parallel=\dfrac{n_t\cos\theta_i-n_i\cos\theta_t}{n_i\cos\theta_t+n_t\cos\theta_i}
  $$
  맨 위의 식은 이 식에서 Snell 법칙으로 $n$을 없앤 것이다.
- **TE의 경계조건**: TE에서는 $\vec E$가 모두 경계면의 접선 방향이므로 첫째 식은
  $$
  E_{0i}+E_{0r}=E_{0t}
  $$
  이다. 둘째 식은 $\vec B$의 접선 성분이 같다는 조건에 $B=nE/c$를 넣어 얻는다.
- **TM의 경계조건**: TM에서는 $\vec B$가 모두 경계면의 접선 방향이므로 첫째 식은
  $$
  n_iE_{0i}+n_iE_{0r}=n_tE_{0t}
  $$
  이다. $\vec E$의 접선 성분은 $\vec E$의 크기에 $\cos\theta$를 곱한 값이다.
- **음수의 뜻**: $r<0$은 반사파의 부호가 뒤집힌다는 뜻이고, 위상이 $\pi$만큼 바뀐다는 말과 같다([[반사의 위상 변화]]).
- **예 (Hecht 예제 4.4)**: 진폭이 1.0 V/m인 빛이 공기에서 유리(1.60)로 30°의 각으로 들어온다. 전기장이 입사면에 수직이므로 이 빛은 TE이다. Snell 법칙과 Fresnel 방정식을 쓰면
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
