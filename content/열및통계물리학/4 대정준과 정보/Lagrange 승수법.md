---
title: "Lagrange 승수법"
tags:
  - 열및통계물리학/대정준-정보
---

> [!abstract] 요지
> 알고 있는 것(제약)만 지키면서 엔트로피를 최대로 만든다. 제약 하나에 승수 하나가 붙고, 그 승수가 열역학 변수이다.

$$
\mathcal F=-\sum P_r\ln P_r-\lambda_0\Big(\sum P_r-1\Big)-\beta\Big(\sum E_rP_r-\bar E\Big)-\alpha\Big(\sum N_rP_r-\bar N\Big)
$$

| 제약 | 승수 | 얻는 분포 | 앙상블 |
| --- | --- | --- | --- |
| $\sum P_r=1$ | $\lambda_0$ | $1/\Omega$ | 미시정준 |
| 평균 에너지 추가 | $\beta=1/k_BT$ | $e^{-\beta E_r}/Z$ | 정준 |
| 평균 입자 수 추가 | $\alpha=-\beta\mu$ | $e^{-\beta E_r-\alpha N_r}/Q$ | 대정준 |

- **그냥 미분하면 안 되는 이유**: $P_r$들은 합이 1이라는 조건으로 묶여 있어서 서로 독립이 아니다.
- **승수를 읽는 법**:
  $$
  S=k_B(\ln Q+\beta\bar E+\alpha\bar N)
  $$
  $\partial S/\partial\bar E=k_B\beta$를 $1/T$와, $\partial S/\partial\bar N=k_B\alpha$를 $-\mu/T$와 비교한다.
- **$\beta$의 뜻**: 평균 에너지 조건이 분포를 누르는 세기이다. $\beta\to0$이면 [[등확률 가정|등확률]]로 돌아간다.
- **수업에서 강조한 점**: 저장고가 없어도 [[온도 β|온도]]가 정의된다. 그 바탕은 [[앙상블 동등성]]이다.
- **앞뒤 노트**: [[Shannon 엔트로피]]에서 출발하여 [[정준 앙상블]]과 [[대정준 앙상블]]에 이른다.

> [!question] 걸렸던 곳
> 괄호 안에 무엇을 넣는지 몰랐다.
> → "(제약이 걸린 합) − (주어진 값)"을 넣는다. $\bar E$와 $\bar N$의 조건은 우리가 아는 정보를 식으로 쓴 것이다.

![[p96_constraints.jpg]]
*필기 96쪽*

출처: 필기 96–100쪽

---

**4 대정준과 정보** 7/8 · 앞: [[Shannon 엔트로피]] · 다음: [[입자 수 요동과 압축률]]
