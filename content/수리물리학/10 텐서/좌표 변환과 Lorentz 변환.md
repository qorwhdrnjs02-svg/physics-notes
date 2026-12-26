---
title: "좌표 변환과 Lorentz 변환"
tags:
  - 수리물리학/텐서
---

> [!abstract] 요지
> 좌표 변환은 기저와 성분을 함께 바꾸고 벡터 자체는 그대로 두는 변환이다. 기저를 $T^{-1}$로 바꾸면 성분은 반대로 $T$로 바뀐다. 위 첨자(반변)는 $T$로, 아래 첨자(공변)는 $T^{-1}$로 바뀌고, 위아래 첨자가 짝지어진 내적은 바뀌지 않는다. Lorentz 변환(Lorentz transformation)은 시공간에서 거리 텐서 $\eta$를 그대로 두는 좌표 변환이다.

$$
e'_j=e_i(T^{-1})^i{}_j,\quad v'^i=T^i{}_jv^j,\qquad e'^i=T^i{}_je^j,\quad v'_j=v_i(T^{-1})^i{}_j,\qquad \Lambda^T\eta\Lambda=\eta
$$

- **언제 꺼내나**: 문제에 더 편한 좌표로 옮길 때(빗면의 축, 움직이는 관성계), 어떤 양이 좌표에 따라 어떻게 바뀌는지 판별할 때 좌표 변환을 쓴다.
- **쓰는 순서**:
  1. 새 기저를 옛 기저로 적어 $T^{-1}$을 읽는다. 새 기저 벡터가 열이 된다.
  2. 역행렬로 $T$를 구한다.
  3. 위 첨자 성분은 $T$, 아래 첨자 성분과 쌍대 기저는 $T^{-1}$로 바꾼다.
  4. 내적 같은 스칼라가 그대로인지 검산한다.
- **공변성**: 물리 법칙은 관찰자가 고른 좌표와 무관해야 한다. $\vec f=m\vec a$는 양변이 같은 방식으로 바뀌어서 어느 기저에서나 $f^j=ma^j$이다. 그래서 물리 법칙은 텐서 식으로 쓴다(covariance).
- **Lorentz 변환**: $x$ 방향으로 속도 $v$로 움직이는 관성계의 좌표는
  $$
  \tilde x^0=\gamma(x^0-\frac vcx^1),\qquad \tilde x^1=\gamma(x^1-\frac vcx^0)
  $$
  이다. $\gamma=\cosh\theta$, $\gamma\frac vc=\sinh\theta$로 두면
  $$
  \begin{gathered}
  \Lambda=\begin{pmatrix}\cosh\theta&-\sinh\theta\\-\sinh\theta&\cosh\theta\end{pmatrix}\\[4pt]
  \tanh\theta=v/c\quad(\text{rapidity})
  \end{gathered}
  $$
- **Lorentz 조건**: $x_\mu x^\mu=\eta_{\mu\nu}x^\mu x^\nu$가 스칼라라서 모든 관성계에서 같아야 한다. 이 조건에서 $\Lambda^T\eta\Lambda=\eta$가 나온다. 이 식은 회전 행렬의 조건 $R^TR=1$과 같은 꼴이다([[수반, 유니터리, Hermite 행렬]]).
- **미분은 공변이다**: 연쇄 법칙을 쓰면
  $$
  \tilde\partial_\mu=\frac{\partial x^\nu}{\partial\tilde x^\mu}\partial_\nu=\partial_\nu(\Lambda^{-1})^\nu{}_\mu
  $$
  이므로 미분 연산자는 아래 첨자 성분처럼 바뀐다.
- **검산**:
  $$
  \det\Lambda=\cosh^2\theta-\sinh^2\theta=1
  $$
  $$
  \Lambda(\theta)^{-1}=\Lambda(-\theta)
  $$
- **다른 과목에서**: 곡선좌표의 기울기 $\partial_if$가 공변 성분이었던 것([[좌표 기저와 국소 기저]])과 4차원 미분이 공변인 것은 모두 연쇄 법칙 때문이다. 성분과 기저가 반대로 바뀌어 벡터가 그대로라는 설명은 [[기저 변환과 대각합]]의 내용을 첨자로 다시 쓴 것이다.

## 생각 흐름

강의자료 여백(편미분방정식 자료 12쪽)에 "반변"이라는 이름을 적어 두었다.

> [!quote] 내 필기에서 (편미분방정식 자료 12쪽)
> 좌표변환에 의해 Component 역시 transformation 한다. 이거 자체를 Contravariant 라고도 한다.
>
> ![[mp2_f6p12_contravariant.jpg]]

2학기 문제집 6-4에서는 기저를 2배로 늘려 보며 같은 내용을 다시 확인했다.

> [!quote] 내 풀이에서 (2학기 문제집 6-4, 편미분방정식 자료 26–27쪽)
> → 우리가 Vector transformation을 하면 1) 기저가 2배 늘어난다 2) Component가 0.5배 줄어든다. 그러하면 여전히 같은 위치를 나타낸다.
>
> ![[mp2_f6p26_twice_half.jpg]]
>
> 5. 각각은 기저로서 변환에 따라 컴포넌트는 반대로 변해야 그 성질을 그대로 유지하기 때문에 컴포넌트는 기저와 다른 첨자를 갖는다
> 6. … Contra Variant는 자신의 관점에서 보면 Co Variant 인 것이다
>
> \*또한, 기본적으로 아래첨자 → 행벡터 취급, 위 첨자 → 열벡터 취급
>
> $v'^\alpha=(T)^\alpha{}_iv^i\longrightarrow e'_\alpha=e_i(T^{-1})^i{}_\alpha$ (Contravariant component, Covariant basis)
>
> $v'_\alpha=v_i(T^{-1})^i{}_\alpha\longrightarrow e'^\alpha=(T)^\alpha{}_ie^i$ (Covariant component, Contravariant basis)
>
> ![[mp2_f6p27_index.jpg]]

**지금 정리**: "반변(contra)"은 성분이 기저와 반대로 바뀐다는 뜻이다. 기저 $e_i$를 2배 하면 성분 $v^i$는 반으로 줄어야 $v^ie_i$가 그대로이다. 그래서 성분과 기저는 첨자가 서로 반대 자리에 있고, 위아래 첨자가 짝지어지면 $T$와 $T^{-1}$이 만나 지워진다.

2학기 문제집 6-7은 1차원 Lorentz 변환에서 미분 연산자가 어떻게 바뀌는지 묻는다.

> [!quote] 내 풀이에서 (2학기 문제집 6-7, 편미분방정식 자료 36쪽)
> 즉, 미분 연산자는 역변환 행렬을 따르므로 공변 벡터이다.
>
> ![[mp2_f6p36_derivative_covariant.jpg]]

**지금 정리**: 위 첨자 좌표 $x^\mu$로 미분하는 연산자는 아래 첨자를 붙여 $\partial_\mu$로 쓴다. 좌표가 미분의 분모에 있어서 미분 연산자는 좌표와 반대로 바뀌기 때문이다.

**문제에서 쓰인 모양**: 새 기저에서 $T$와 쌍대 기저 구하기 (2학기 문제집 6-4). 1차원 boost 행렬을 쓰고, cosh, sinh로 매개화하고, 역행렬, 공변 성분 $x_\mu=(ct,-x)$, 미분의 변환을 차례로 구하기 (6-7).

**함께 볼 노트**: [[쌍대 기저와 Minkowski 거리]] · [[기저 변환과 대각합]] · [[좌표 기저와 국소 기저]] · [[텐서의 일반형과 분류]]

출처: 강의자료 2학기 5장 5.2.1절, 5.2.3절 · 편미분방정식 자료 필기 12쪽 · 2학기 문제집 6 풀이 (편미분방정식 자료 26–36쪽)

---

**10 텐서** 3/4 · 앞: [[쌍대 기저와 Minkowski 거리]] · 다음: [[텐서의 일반형과 분류]]
