---
title: "Schmidt 분해"
tags:
  - 양자정보학/얽힘
---

> [!abstract] 요지
> Schmidt 분해는 두 계 A, B의 순수상태를 "같은 번호의 기저끼리만 짝지은" 합으로 쓰는 것이다(Schmidt decomposition). A의 정규직교 기저 하나와 B의 정규직교 기저 하나를 잘 고르면 어떤 순수상태든 이렇게 쓸 수 있다. 합의 계수 $\lambda_i$는 음이 아닌 실수이고, 0이 아닌 $\lambda_i$의 개수가 Schmidt 수이다.

$$
|\psi\rangle_{AB}=\sum_i\lambda_i\,|\tilde i\rangle_A|\tilde i\rangle_B,\qquad\lambda_i\ge0,\quad\sum_i\lambda_i^2=1
$$

- **무엇이 특별한가**: 일반 기저에서는 $|i\rangle_A|\alpha\rangle_B$의 모든 짝이 상태에 섞인다([[복합계와 텐서곱]]). Schmidt 기저에서는 $|\tilde0\rangle_A$와 $|\tilde0\rangle_B$, $|\tilde1\rangle_A$와 $|\tilde1\rangle_B$만 짝을 이룬다. 그래서 A를 $|\tilde i\rangle_A$로 재면 B는 반드시 $|\tilde i\rangle_B$이다.
- **$\lambda_i^2$의 뜻**: $\lambda_i^2$은 A를 $|\tilde i\rangle_A$에서 발견할 확률이자 B를 $|\tilde i\rangle_B$에서 발견할 확률이다. 두 사건이 늘 함께 일어나므로 두 확률이 같다.
- **찾는 법**: 두 [[환산 밀도 연산자]] $\rho_A$, $\rho_B$를 대각화한다. 두 연산자의 고유벡터가 Schmidt 기저이고 고유값이 $\lambda_i^2$이다. $\rho_A$와 $\rho_B$의 0 아닌 고유값은 같다.
- **쓰는 순서**:
  1. $$
     |\psi\rangle=|a_0\rangle_A|0\rangle_B+|a_1\rangle_A|1\rangle_B
     $$
     처럼 상태를 B의 기저로 묶어
     $$
     \rho_A=|a_0\rangle\langle a_0|+|a_1\rangle\langle a_1|
     $$
     을 만든다.
  2. $\rho_A$의 고유값 $\mu_i$와 규격화된 고유벡터 $|\tilde i\rangle_A$를 구한다.
  3. Schmidt 계수는 $\lambda_i=\sqrt{\mu_i}$이다.
  4. $|\tilde i\rangle_B$는
     $$
     {}_A\langle\tilde i|\psi\rangle=\lambda_i|\tilde i\rangle_B
     $$
     로 얻는다.
- **검산**: $|\tilde i\rangle_A$끼리 직교하는지, $\sum\lambda_i^2=1$인지 본다. B의 기저로 묶기만 해서 얻은 $|a_0\rangle,|a_1\rangle$은 보통 서로 직교하지 않고 규격화도 되어 있지 않다(연습문제 1.2에서 걸린 곳).
- **Schmidt 수**: 곱 상태의 Schmidt 수는 1이고, 얽힌 상태의 Schmidt 수는 2 이상이다. 교재는 3장에서 Schmidt 수로 얽힘을 정량적으로 정의한다고 했다.
- **문제에서 쓰인 모양**: 네 항짜리 두 큐비트 상태를 $|0\rangle_B$, $|1\rangle_B$로 묶어 Schmidt 수를 센다 (연습문제 1.1). (a)와 (b)의 Schmidt 수는 2이다. (c)는 $\frac12(|0\rangle-|1\rangle)_A(|0\rangle-|1\rangle)_B$로 쪼개지는 곱 상태이므로 Schmidt 수가 1이다.
- **수리물리에서**: Schmidt 분해는 계수 행렬 $C$의 특이값 분해이고, 계산할 때는 $\rho_A=CC^\dagger$를 대각화한다([[대각화와 고유값]]). 기저를 바꾼 뒤에도 $\rho_A$의 대각합은 1로 남는다([[기저 변환과 대각합]]).

## 생각 흐름

> [!quote] 내 필기에서 (1장 정리 3쪽)
> ※ Q. 기존의 기저가 남아 있음에 관계없는지?
>
> A. 기저 변환은 $H_A$, $H_B$ 각각 독립적으로 이뤄지는 것이므로 정당.
>
> ![[qi_c1p3_basis.jpg]]

**지금 정리**: A 쪽만 $|\pm\rangle$로 바꾸고 B 쪽은 $|0\rangle,|1\rangle$로 두어도 된다. A 공간의 기저와 B 공간의 기저는 따로 고를 수 있다. Schmidt 분해도 A와 B의 기저를 각각 따로 바꾸는 일이다. 다만 3쪽의 예 $\alpha|0\rangle_A|0\rangle_B+\beta|1\rangle_A|0\rangle_B$는 B가 늘 $|0\rangle$인 곱 상태라서 Schmidt 수가 1이다.

> [!quote] 내 필기에서 (1장 정리 4쪽)
> Q. $\lambda_i^2$이 공통적으로 A와 B의 상태에 대한 확률?
>
> A. 그렇다 왜냐하면 두 사건이 사실상 같은 확률이라서 그렇다.
>
> ▷슈미트 형태를 풀어쓰면
>
> $|\Psi\rangle=\lambda_0|\tilde0\rangle_A|\tilde0\rangle_B+\lambda_1|\tilde1\rangle_A|\tilde1\rangle_B$
>
> 즉, A가 $|\tilde0\rangle_A$면 B는 반드시 $|\tilde0\rangle_B$
>
> ![[qi_c1p4_prob.jpg]]

> [!quote] 내 필기에서 (1장 정리 4쪽)
> Q. 일반 기저와의 차이점은?
>
> A. 뒤에서 해결할 예제 2를 미리 살피면
>
> i) 일반기저
> $$
> |\Psi\rangle=\frac{1}{2\sqrt2}(\sqrt3|00\rangle+|01\rangle+\sqrt3|10\rangle-|11\rangle)
> $$
> … A가 0일 확률 $\frac12$, B가 0일 확률 $\frac34$ → A와 B의 확률이 다르다.
>
> ii) 슈미트 기저 같은 상태를
> $$
> |\Psi\rangle=\frac{\sqrt3}{2}|+\rangle_A|0\rangle_B+\frac12|-\rangle_A|1\rangle_B
> $$
> 로 쓰면 → A가 $|+\rangle$일 확률 : $\frac34$, B가 $|0\rangle$일 확률 : $\frac34$ 인 것.
>
> ![[qi_c1p4_compare.jpg]]

**지금 정리**: 일반 기저에서는 A의 측정 확률과 B의 측정 확률이 서로 다르다. Schmidt 기저에서는 짝이 되는 $|\tilde i\rangle_A$와 $|\tilde i\rangle_B$의 확률이 $\lambda_i^2$ 하나로 묶인다. 5쪽 위의 식 $\sum\lambda_i^2|\tilde i\rangle_A|\tilde i\rangle_B$는 $\sum\lambda_i|\tilde i\rangle_A|\tilde i\rangle_B$를 잘못 옮긴 것이다(제곱은 $\rho_A$, $\rho_B$의 고유값 쪽에 붙는다).

> [!quote] 내 필기에서 (1장 정리 26쪽, 연습문제 1.2)
> orthonormal 해야 하는데 그렇지 못하므로
>
> 잘못된 답
>
> ![[qi_c1p26_wrong.jpg]]

**지금 정리**: 처음에 적은 답은 $|0\rangle_B$, $|1\rangle_B$로 묶은 A 쪽 벡터에 $|\pm\rangle_A$라는 이름을 붙였다. 그 두 벡터는 서로 직교하지 않으므로 Schmidt 기저가 아니다. 다시 $\rho_A$를 대각화해서 고유값 $\frac13,\frac23$을 얻었고, 바른 답은 다음과 같다.
$$
|\psi\rangle=\frac{1}{\sqrt3}|+\rangle_A|+\rangle_B+\sqrt{\frac23}|-\rangle_A|-\rangle_B
$$
이 상태의 Schmidt 수는 2이다. 풀이 중간에 고유값을 $\lambda_0=\frac13$로 적었는데, 이것은 $\lambda_0^2$이다.

**함께 볼 노트**: [[복합계와 텐서곱]] · [[환산 밀도 연산자]] · [[대각화와 고유값]] · [[두 스핀의 덧셈]]

출처: 1장 정리 2–7, 25–28쪽 (교재 1.3절, 연습문제 1.1, 1.2)

---

**1 양자 정보를 위한 물리학** 3/11 · 앞: [[복합계와 텐서곱]] · 다음: [[밀도 연산자]]
