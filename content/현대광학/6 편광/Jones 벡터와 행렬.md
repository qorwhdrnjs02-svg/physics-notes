---
title: "Jones 벡터와 행렬"
tags:
  - 현대광학/편광
---

> [!abstract] 요지
> Jones 벡터는 편광 상태를 진폭과 위상만 담아 쓴 두 성분의 복소 벡터이다. Jones 행렬은 편광자와 파장판 같은 소자를 나타내는 2×2 행렬이다. 빛이 소자를 지나면 Jones 벡터에 그 소자의 Jones 행렬이 곱해진다.

$$
\tilde{\mathbf E}=\begin{pmatrix}E_{0x}e^{i\varphi_x}\\E_{0y}e^{i\varphi_y}\end{pmatrix},\qquad\mathbf E_t=\mathcal A\,\mathbf E_i
$$

| 편광 | 수평 | 수직 | $45°$ | 오른원 | 왼원 |
| --- | --- | --- | --- | --- | --- |
| Jones 벡터 | $\binom10$ | $\binom01$ | $\frac{1}{\sqrt2}\binom11$ | $\frac{1}{\sqrt2}\binom{1}{-i}$ | $\frac{1}{\sqrt2}\binom1i$ |

| 소자 | 행렬 |
| --- | --- |
| $x$ 편광자 | $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ |
| 파장판 (빠른 축 $x$) | $\begin{pmatrix}1&0\\0&e^{i\varepsilon}\end{pmatrix}$ |
| 반파장판 | $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ |
| 4분의 1 파장판 | $\begin{pmatrix}1&0\\0&i\end{pmatrix}$ |

- **정규화**: Jones 벡터로 나타내려는 것은 편광 상태이고, 전체 위상이나 세기가 아니다. 그래서 두 성분의 공통 인자를 떼고 벡터의 크기를 1로 맞춘다.
- **기울어진 소자**: 기울어진 소자의 행렬을 구할 때는 좌표를 돌려 소자의 축을 $x$축에 맞추고, 이미 아는 행렬을 곱한 다음, 좌표를 다시 되돌린다.
  $$
  \begin{gathered}
  \mathcal A_\theta=R(-\theta)\,\mathcal A\,R(\theta)\\[4pt]
  R(\theta)=\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}
  \end{gathered}
  $$
  곱한 행렬은 오른쪽 것부터 벡터에 작용한다.
- **결과**: 기울어진 편광자의 행렬은
  $$
  \begin{pmatrix}\cos^2\theta&\cos\theta\sin\theta\\\cos\theta\sin\theta&\sin^2\theta\end{pmatrix}
  $$
  이고, 기울어진 반파장판의 행렬은
  $$
  \begin{pmatrix}\cos2\theta&\sin2\theta\\\sin2\theta&-\cos2\theta\end{pmatrix}
  $$
  이다. $45°$로 기울인 반파장판은 $\binom10$과 $\binom01$을 서로 바꾼다.
- **편광자와 파장판의 구분**: 소자의 축을 $x$축에 맞추었을 때 대각 원소에 0이 있으면 한 성분을 지우는 편광자이고, 대각 원소의 크기가 모두 1이면 위상만 바꾸는 파장판이다.
- **양자역학과 같은 꼴**: 두 성분 복소 벡터와 2×2 행렬은 [[스핀 ½]]과 [[Pauli 행렬]]의 언어와 같다. 오른원과 왼원은 수평과 수직을 다른 기저로 다시 쓴 것이다([[스핀 측정]]).
- **수리물리에서**: 파장판의 행렬은 유니터리라서 빛의 세기를 바꾸지 않는다. 기울어진 소자를 $R(-\theta)\,\mathcal A\,R(\theta)$로 만드는 것은 기저를 바꾸고, 이미 아는 행렬을 곱하고, 기저를 되돌리는 계산이다([[수반, 유니터리, Hermite 행렬]]).

**함께 볼 노트**: [[편광 상태]] · [[파장판]] · [[광선 행렬]] · [[내적과 거리 텐서]] · [[선형사상과 행렬]]

![[opt_ch8-3_5740.jpg]]
*강의 판서 (Ch.8 편광 ③, 57:40–67:00): Jones 벡터와 정규화*

![[opt_ch8-4_0630.jpg]]
*강의 판서 (Ch.8 ④ · Ch.9 ①, 06:30–18:00): 편광자의 행렬과 좌표 회전*

![[opt_ch8-4_1800.jpg]]
*강의 판서 (Ch.8 ④ · Ch.9 ①, 18:00–25:15): 파장판의 행렬*

출처: 인강 판서, Hecht 8.12

---

**6 편광** 5/5 · 앞: [[파장판]] · 다음: [[두 파동의 간섭]]
