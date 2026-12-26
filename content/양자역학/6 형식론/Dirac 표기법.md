---
title: "Dirac 표기법"
tags:
  - 양자역학/형식론
---

> [!abstract] 요지
> Dirac 표기법에서는 상태 벡터를 $|v\rangle$로, 내적을 $\langle u|v\rangle$로 적는다(bra-ket notation). 정규직교 기저를 고르면 벡터는 성분의 열이 되고 연산자는 행렬이 된다.

$$
v_i=\langle i|v\rangle,\qquad\sum_i|i\rangle\langle i|=1,\qquad\Omega_{ij}=\langle i|\hat\Omega|j\rangle
$$

- **기저**: 벡터공간에서 선형독립인 벡터를 가장 많이 모았을 때 그 개수가 차원이다. 그렇게 모은 벡터들이 기저이고, 모든 벡터를
  $$
  |v\rangle=\sum_iv_i|i\rangle
  $$
  로 쓸 수 있다. 이때 성분 $v_i$는 하나로 정해진다. $2\times2$ 행렬의 공간은 4차원이다.
- **정규직교 기저**:
  $$
  \langle i|j\rangle=\delta_{ij}
  $$
  벡터의 길이는 $\sqrt{\langle v|v\rangle}$이다. 아무 기저에서 정규직교 기저를 만드는 순서가 Gram–Schmidt 방법이다([[정사영과 정규직교 기저]]).
- **성분은 내적**: 벡터의 성분은 기저 벡터와의 내적이다.
  $$
  v_k=\langle k|v\rangle
  $$
  두 벡터의 내적을 성분으로 쓰면
  $$
  \langle v|w\rangle=\sum_iv_i^*w_i
  $$
  가 된다.
- **항등 연산자**:
  $$
  |v\rangle=\sum_i|i\rangle\langle i|v\rangle
  $$
  이므로 $\sum_i|i\rangle\langle i|$는 아무것도 바꾸지 않는 연산자이다. 이 연산자를 식 사이에 끼워 넣으면 기저를 바꿀 수 있다([[δ 기저와 Fourier 기저]]의 완비성 관계).
- **연산자는 행렬**: $|v'\rangle=\hat\Omega|v\rangle$의 성분은
  $$
  v_i'=\sum_j\Omega_{ij}v_j
  $$
  이다. 이 식은 행렬에 열벡터를 곱한 것과 같다([[선형사상과 행렬]]).
- **앞의 것과 잇기**: 정상상태로 펼칠 때 쓴 계수
  $$
  c_n=\int\psi_n^*\Psi\,dx
  $$
  는 $\langle\psi_n|\Psi\rangle$이다([[전개 계수와 에너지 측정]]).
- **쓰이는 곳**: 스핀은 처음부터 성분 두 개와 $2\times2$ 행렬로 적는다([[Pauli 행렬]], [[스핀 측정]]). 섭동 행렬 $W_{ij}=\langle i|H'|j\rangle$도 이 꼴이다([[축퇴 섭동론]]).
- **양자정보에서**: 상태를 $|\psi\rangle\langle\psi|$라는 연산자로 쓴 것이 [[밀도 연산자]]이다. 대각합 $\sum_x\langle x|A|x\rangle$은 항등 연산자 $\sum_x|x\rangle\langle x|$를 끼워 넣어 얻는다.

## 생각 흐름

> [!quote] 내 필기에서 (수업 필기 61쪽)
> \* Component
>
> ↳ $v_k=\langle k|v\rangle$
>
> $=\sum_i|i\rangle\langle i||v\rangle$
>
> operator의 역할.
>
> $\sum_i|i\rangle\langle i|=\mathbb I$ ; identity operator.
>
> ![[qm1_b61_identity.jpg]]

**지금 정리**: $\langle i|v\rangle$는 수이고 $|i\rangle\langle i|$는 연산자이다. 이 연산자는 뒤에 오는 벡터에서 $|i\rangle$ 방향의 성분을 뽑아 그 방향으로 다시 세운다. 이렇게 세운 벡터를 모든 방향에 대해 더하면 원래 벡터가 돌아온다.

**함께 볼 노트**: [[상태 벡터와 Hilbert 공간]] · [[관측량과 Hermite 연산자]] · [[정사영과 정규직교 기저]] · [[선형사상과 행렬]] · [[같은 공간을 다르게 쪼갠다]]

출처: 수업 필기 59–61쪽

---

**6 형식론** 2/3 · 앞: [[상태 벡터와 Hilbert 공간]] · 다음: [[관측량과 Hermite 연산자]]
