---
title: "POVM"
tags:
  - 양자정보학/측정
---

> [!abstract] 요지
> POVM은 합이 $I$이고 기댓값이 0 이상인 연산자 $\Pi_m$의 묶음으로 적는 일반적인 측정이다(positive operator-valued measure). 계에 보조계를 붙여 큰 공간에서 사영 측정을 한 뒤 보조계를 대각합으로 지우면, 원래 계에만 작용하는 연산자 $\Pi_m$이 남는다. $\Pi_m$은 사영 연산자일 필요가 없고 서로 직교하지 않아도 되며, $\Pi_m$의 개수가 공간의 차원보다 많아도 된다.

$$
P_m=\mathrm{Tr}\{\mathbb P_m(\rho\otimes\rho_{aux})\}=\mathrm{Tr}(\Pi_m\rho),\qquad\Pi_m=\mathrm{Tr}_{aux}\{\mathbb P_m(I\otimes\rho_{aux})\},\qquad\sum_m\Pi_m=I
$$

- **von Neumann 측정부터**: von Neumann 측정에서는 사영 연산자와 확률을 다음과 같이 쓴다.
  $$
  \mathbb P_m=|\Phi_m\rangle\langle\Phi_m|,\qquad P_m=\langle\psi|\mathbb P_m|\psi\rangle=|\langle\Phi_m|\psi\rangle|^2
  $$
  상태 $|\psi\rangle$에 결과 $|\Phi_m\rangle$이 얼마나 들어 있는지 재는 측정이다.
- **보조계를 붙인다**: 보조계 상태 $\rho_{aux}$는 실험자가 미리 준비해 알고 있다. $\mathbb P_m$은 큰 공간 전체에 작용하므로, 일반적으로는 원래 계의 측정과 보조계의 측정으로 나뉘지 않는다. 그래도 $\rho_{aux}$를 이미 알고 있으므로 보조계의 첨자를 미리 합해 버릴 수 있다. $\Pi_m$을 성분으로 쓰면 다음과 같다.
  $$
  (\Pi_m)_{ln}=\sum_{r,s}(\mathbb P_m)_{lr,ns}(\rho_{aux})_{sr}
  $$
  이 합은 [[환산 밀도 연산자]]에서 쓰는 부분 대각합과 같은 계산이다.
- **두 조건**: 확률의 합이 1이고 $\mathrm{Tr}\rho=1$이므로 $\sum_m\Pi_m=I$이다. 모든 $|\psi\rangle$에 대해 $\langle\psi|\Pi_m|\psi\rangle$가 확률이므로 이 기댓값은 실수이고 0 이상이다. 모든 상태에서 기댓값이 실수인 연산자는 Hermite 연산자이다([[관측량과 Hermite 연산자]]).
- **사영 측정과 비교**: $\mathbb P_m$은 $|\psi_m\rangle\langle\psi_m|$ 꼴이고 서로 직교하며($\mathbb P_m\mathbb P_n=0$) 개수가 공간의 차원과 같다. $\Pi_m$은 앞에 계수가 붙어도 되고 서로 직교하지 않아도 되며, 개수가 차원보다 많아도 된다. 오류 없는 상태 구별에서는 2차원인 큐비트에 $\Pi_m$이 3개 있다.
- **진폭으로 보기**: 입력 $|\psi\rangle|0\rangle_{aux}$와 큰 공간의 기저 $|\Phi_m\rangle$의 내적은 $\langle u_m|\psi\rangle$ 꼴이 된다. 그래서 확률과 연산자는 다음과 같다.
  $$
  P_m=|\langle u_m|\psi\rangle|^2,\qquad \Pi_m=|u_m\rangle\langle u_m|
  $$
- **오류 없는 구별의 POVM**: $t=\tan\frac\alpha2$로 두고
  $$
  |u_1\rangle=\frac{1}{\sqrt2}(t|0\rangle-|1\rangle)
  $$
  과 같은 벡터 세 개로 $\Pi_m$을 만들어 정리하면 다음과 같다.
  $$
  \begin{gathered}
  \Pi_1=\frac{1}{2\cos^2(\alpha/2)}|\psi_2^\perp\rangle\langle\psi_2^\perp|\\[4pt]
  \Pi_2=\frac{1}{2\cos^2(\alpha/2)}|\psi_1^\perp\rangle\langle\psi_1^\perp|\\[4pt]
  \Pi_3=(1-\tan^2\frac\alpha2)|0\rangle\langle0|
  \end{gathered}
  $$
  $\Pi_1$에 해당하는 결과가 나오면 처음 상태는 $|\psi_2\rangle$일 수 없으므로 확실히 $|\psi_1\rangle$이다([[오류 없는 상태 구별]]).
- **검산**: 세 $\Pi_m$을 더하면 $I$가 되는지 확인한다. 앞의 두 개를 더하면
  $$
  \Pi_1+\Pi_2=\tan^2\frac\alpha2|0\rangle\langle0|+|1\rangle\langle1|
  $$
  이고, $\Pi_3$을 마저 더하면 $I$가 된다.

## 생각 흐름

> [!quote] 내 필기에서 (1장 정리 11쪽)
> Q. 특정한 결과 m은 무엇이고 폰노이만 측정실험 operator $\mathbb P_m$은 어떻게 작용하는가
>
> A. 우선 $\mathbb P_m$부터 정의하면 $\mathbb P_m=|\Phi_m\rangle\langle\Phi_m|$ 이다. 여기서 $|\Phi_m\rangle$이 바로 우리가 얻고 싶은 결과 m이다.
>
> 폰 노이만 측정 실험이 애초에 실제 우리가 "측정하려는 상태 $|\psi\rangle$"에 우리가 "얻으려고 하는 상태 $|m\rangle$"이 얼만큼 포함되어 있는지 확인하는 목적의 실험이었던 것을 상기하면
>
> $\mathbb P_m|\psi\rangle=|\Phi_m\rangle\langle\Phi_m|\psi\rangle$ 이고 따라서
>
> $$
> P_m=\langle\psi|\mathbb P_m|\psi\rangle=\langle\psi|\Phi_m\rangle\langle\Phi_m|\psi\rangle=|\langle\Phi_m|\psi\rangle|^2
> $$
> 인 것이 이상하지 않다.
>
> ![[qi_c1p11_povmq.jpg]]

> [!quote] 내 필기에서 (1장 정리 13쪽)
> Q. 두 조건이 왜 $\Pi_m$이 Hermitian 임을 강제하는가
>
> A. i) $\sum_m\Pi_m=I$ → $\Pi_1+\Pi_2+\cdots\Pi_m=I$ 이므로 각 POVM operator $\Pi$의 대각성분은 실수
>
> ii) $\langle\psi|\Pi_m|\psi\rangle$ 상태 $|\psi\rangle$에서 상태 $|\psi_m\rangle$을 측정할 확률
>
> … → 확률이므로 실수 결과가 나오려면 $c=d^*$ 이어야 한다.
>
> ![[qi_c1p13_hermite.jpg]]

**지금 정리**: $\Pi_m$이 Hermite임을 보일 때 결정적인 조건은 필기의 ii)이다. $|0\rangle$, $|1\rangle$을 넣으면 대각 성분 $a$, $b$가 실수로 나오고, $\frac{1}{\sqrt2}(|0\rangle+|1\rangle)$과 $\frac{1}{\sqrt2}(|0\rangle+i|1\rangle)$을 넣으면 비대각 성분 사이에 $c=d^*$라는 관계가 나온다. i)의 $\sum\Pi_m=I$만으로는 각 $\Pi_m$의 대각 성분이 실수라고 할 수 없다(합만 실수이면 된다).

> [!quote] 내 필기에서 (1장 정리 13쪽)
> 이를 통해 $\mathbb P_m$과 $\Pi_m$의 차이에 대해서 한눈에 정리할 수 있는데 핵심은 $\Pi_m$이 투영연산자 $\mathbb P_m$보다 더 느슨한 조건에서 사용이 가능하다는 점이다.
>
> ![[qi_c1p13_looser.jpg]]
>
> ![[qi_c1p14_table.jpg]]

> [!quote] 내 필기에서 (1장 정리 15쪽)
> 초기에 장치에 입력하는 입력값이 $|\psi\rangle|0\rangle_{aux}$ 이니. 이것이 각 기저에 얼마나 대응하는지 보기 위해 $|\Phi_m\rangle$과 내적하면
>
> $$
> (\langle\Phi_m|\psi\rangle|0\rangle_{aux})=(\langle\Phi|0\rangle_{aux}\ |\psi\rangle)
> $$
> 인데, $|0\rangle_{aux}$의 연산이 $|\Phi_m\rangle$의 보조계에만 작용하므로 여전히 벡터이고 해당 벡터를 $|u_m\rangle$이라고 이름짓는 것이다.
>
> ![[qi_c1p15_input.jpg]]

**지금 정리**: 보조계 쪽 내적만 먼저 하면 큰 공간의 기저 벡터가 원래 계의 벡터 $|u_m\rangle$로 줄어든다. 이 $|u_m\rangle$은 규격화되어 있지 않아도 되고 서로 직교하지 않아도 된다. 이것이 $\Pi_m$이 "느슨한" 까닭이다.

**함께 볼 노트**: [[오류 없는 상태 구별]] · [[밀도 연산자]] · [[환산 밀도 연산자]] · [[관측량과 Hermite 연산자]] · [[전개 계수와 에너지 측정]]

출처: 1장 정리 11–16쪽 (교재 1.4.3절)

---

**1 양자 정보를 위한 물리학** 8/11 · 앞: [[오류 없는 상태 구별]] · 다음: [[순수상태와 혼합상태]]
