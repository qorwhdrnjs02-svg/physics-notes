---
title: "Boltzmann 엔트로피"
tags:
  - 열및통계물리학/확률-미시정준
---

> [!abstract] 요지
> Boltzmann 엔트로피는 계가 가질 수 있는 상태 수에 로그를 취한 양이다. 고립된 전체 계는 전체 엔트로피가 최대가 되는 곳에서 평형을 이룬다.

$$
S=k_B\ln\Omega,\qquad T\,dS=dE+p\,dV
$$

- **둘째 식의 유래**: $\ln\Omega$의 전미분에 $\partial\ln\Omega/\partial E=\beta$와 $\partial\ln\Omega/\partial V=\beta p$를 넣으면 둘째 식이 나온다.
- **이상기체**: 이상기체의 상태 수는
  $$
  \ln\Omega=\frac{3N}{2}\ln E+N\ln V+\cdots
  $$
  를 만족한다. 이 식을 $E$로 한 번 미분하면 $E=\frac32Nk_BT$가 나오고, $V$로 한 번 미분하면 $pV=Nk_BT$가 나온다.
- **열역학과의 관계**: 이 엔트로피는 [[Clausius 부등식과 엔트로피]]에서 열로 정의한 엔트로피와 같은 양이다.
- **확률로 쓴 꼴**: 엔트로피를 상태 수 대신 확률분포로 쓴 식이 [[Shannon 엔트로피]]이다.
- **입자 수가 변할 때**: $\ln\Omega$의 전미분에 $dN$ 항이 하나 더 붙는다.
  $$
  d\ln\Omega=\beta\,dE+\beta p\,dV-\beta\mu\,dN
  $$
  이 $dN$ 항의 계수가 [[화학 퍼텐셜 μ]]를 정의한다.

출처: 필기 13쪽, 16–18쪽

---

**1 확률과 미시정준** 7/8 · 앞: [[온도 β]] · 다음: [[음의 온도]]
