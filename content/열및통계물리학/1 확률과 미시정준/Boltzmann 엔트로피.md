---
title: "Boltzmann 엔트로피"
tags:
  - 열및통계물리학/확률-미시정준
---

> [!abstract] 요지
> 엔트로피는 상태 수의 로그이다. 전체 엔트로피가 최대인 곳이 평형이다.

$$
S=k_B\ln\Omega,\qquad T\,dS=dE+p\,dV
$$

- **둘째 식의 유래**: $\partial\ln\Omega/\partial E=\beta$와 $\partial\ln\Omega/\partial V=\beta p$를 $\ln\Omega$의 전미분에 넣는다.
- **이상기체**:
  $$
  \ln\Omega=\frac{3N}{2}\ln E+N\ln V+\cdots
  $$
  이므로 미분 한 번으로 $E=\frac32Nk_BT$와 $pV=Nk_BT$가 나온다.
- **열역학과의 관계**: [[Clausius 부등식과 엔트로피]]에서 정의한 엔트로피와 같은 양이다.
- **확률로 쓴 꼴**: [[Shannon 엔트로피]]이다.
- **입자 수가 변할 때**:
  $$
  d\ln\Omega=\beta\,dE+\beta p\,dV-\beta\mu\,dN
  $$
  여기서 [[화학 퍼텐셜 μ]]가 정의된다.

출처: 필기 13쪽, 16–18쪽

---

**1 확률과 미시정준** 7/8 · 앞: [[온도 β]] · 다음: [[음의 온도]]
