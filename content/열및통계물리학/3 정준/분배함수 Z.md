---
title: "분배함수 Z"
tags:
  - 열및통계물리학/정준
---

> [!abstract] 요지
> 모든 상태의 Boltzmann 인자를 더한 것(partition function)이다. 그 로그 하나에 열역학이 모두 들어 있다.

$$
Z=\sum_re^{-\beta E_r},\qquad F=-k_BT\ln Z
$$

| 구하는 것 | $\ln Z$로 쓴 식 |
| --- | --- |
| 내부에너지 | $U=-\partial\ln Z/\partial\beta$ |
| 에너지 요동 | $\overline{(\Delta E)^2}=\partial^2\ln Z/\partial\beta^2=k_BT^2C_V$ |
| 압력 | $\beta p=\partial\ln Z/\partial V$ |
| 엔트로피 | $S=k_B(\ln Z+\beta U)$ |

- **$F$와 이어지는 이유**:
  $$
  Z=\sum_E\Omega(E)e^{-\beta E}
  $$
  에서 빠르게 느는 $\Omega$와 빠르게 주는 $e^{-\beta E}$의 곱은 $\bar E$에서 뾰족하다. 그래서
  $$
  \ln Z\simeq S/k_B-\beta U
  $$
- **독립인 부분계**: $Z=Z_1^N$이다. 구별할 수 없는 입자로 된 기체는 $Z_1^N/N!$이다.
- **평균을 뽑는 원리**: [[로그를 미분하면 평균]] 노트에 있다.
- **예**: [[고전 이상기체]], [[양자 조화진동자]], [[일반 j 상자성]].

> [!question] 걸렸던 곳
> "$Z_1$과 $Z_j$는 서로 다른 것인가?"
> → 같은 것이다. 둘 다 원자 하나의 분배함수이고, $j$에 따라 식이 달라질 뿐이므로 $Z_1(j)$로 쓰면 된다.

**함께 볼 노트**: [[봉우리 폭은 √N분의 1]]

출처: 필기 57쪽, 67–68쪽, 71쪽

---

**3 정준** 5/13 · 앞: [[스핀 ½ 상자성]] · 다음: [[고전 이상기체]]
