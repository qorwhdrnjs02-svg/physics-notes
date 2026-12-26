---
title: "Maxwell 변형력 텐서"
tags:
  - 전기자기학/보존법칙
---

> [!abstract] 요지
> Maxwell 변형력 텐서 $\overleftrightarrow T$(Maxwell stress tensor)는 표면의 장이 그 면의 단위 넓이에 주는 힘을 모은 텐서이다. 장이 시간에 따라 변하지 않으면, 어떤 부피 안의 전하가 받는 전자기력 전체를 이 텐서로 그 부피를 둘러싼 표면의 장만으로 적을 수 있다.

$$
T_{ij}=\epsilon_0\left(E_iE_j-\frac12\delta_{ij}E^2\right)+\frac{1}{\mu_0}\left(B_iB_j-\frac12\delta_{ij}B^2\right)
$$

$$
\vec F=\oint_{\mathcal S}\overleftrightarrow T\cdot d\vec a-\epsilon_0\mu_0\frac{d}{dt}\int_{\mathcal V}\vec S\,d\tau
$$

- **기호**: $\delta_{ij}$는 $i=j$이면 1, 아니면 0이다. 힘 식의
  $$
  \vec S=\frac{1}{\mu_0}\vec E\times\vec B
  $$
  는 [[Poynting 정리]]의 Poynting 벡터이다.
- **유도**: 단위 부피가 받는 힘 $\vec f=\rho\vec E+\vec J\times\vec B$에서 Maxwell 방정식으로 $\rho$와 $\vec J$를 지우고 장만 남긴다. 결과는 다음과 같다.
  $$
  \vec f=\nabla\cdot\overleftrightarrow T-\epsilon_0\mu_0\frac{\partial\vec S}{\partial t}
  $$
- **성분의 뜻**: $T_{ij}$는 $j$ 방향을 향한 면의 단위 넓이가 받는 $i$ 방향의 힘이다.
  - 대각 성분 $T_{xx}$, $T_{yy}$, $T_{zz}$: 면을 수직으로 누르거나 당기는 압력이다.
  - 나머지 성분: 면을 따라 미는 층밀리기이다.
- **첨자가 둘인 까닭**: 면의 방향과 힘의 방향을 따로 나타내야 해서 첨자가 둘이다. 면이 받는 힘은
  $$
  (\overleftrightarrow T\cdot d\vec a)_i=\sum_jT_{ij}\,da_j
  $$
  이고, 이 힘은 벡터이다. 텐서의 정의는 [[텐서의 일반형과 분류]]에 있다.
- **정적인 경우**: 장이 시간에 따라 변하지 않으면 힘 식의 둘째 항이 사라져 다음 식만 남는다.
  $$
  \vec F=\oint\overleftrightarrow T\cdot d\vec a
  $$
- **쓰는 순서**:
  1. 힘을 구하려는 전하만 감싸는 닫힌 면을 잡는다.
  2. 힘의 방향을 대칭으로 먼저 정하고, 그 방향의 성분에 필요한 $T_{ij}$만 고른다.
  3. 면 위의 장으로 $T_{ij}$를 적어 적분한다.
- **면은 고를 수 있다**: 같은 전하만 감싸면 어떤 면을 잡아도 답이 같다. 장이 면에 나란하거나 수직인 평면, 그리고 장이 0으로 가는 먼 곳의 면을 이어 닫힌 면을 만들면 적분이 한 성분으로 줄어든다.
- **대표 결과**:

| 상황 | 힘 |
| --- | --- |
| 고르게 대전된 속이 찬 구(전하 $Q$, 반지름 $R$)의 북반구가 받는 힘 (Example 8.2) | $\frac{3Q^2}{64\pi\epsilon_0R^2}$, 밀어냄 |
| 도는 구 껍질(표면 전하 $\sigma$, 각속도 $\omega$)의 북반구가 받는 자기력 (Problem 8.3) | $\frac\pi4\mu_0\sigma^2\omega^2R^4$, 끌어당김 |
| 두 점전하 사이의 평면에서 적분 (Problem 8.4) | Coulomb 법칙이 다시 나온다 |

## 생각 흐름

> [!quote] 내 필기에서 (Sol8 4쪽, Example 8.2)
> 남반구에 분포한 전하에 의해 북반구가 받는힘을 구하는 문제
>
> ↳ $\vec F=\oint_S\overleftrightarrow T\cdot d\vec a$ 를 이용하기 때문에 폐곡면에 대해서 계산하면되고
>
> i) 공껍질 반쪽 ,
>
> ii) 아래 Disk에 대한 연산을 하면 된다.
>
> ![[em_s8p04_hemisphere.jpg]]

**지금 정리**: 북반구를 감싸는 닫힌 면은 둥근 지붕과 바닥의 원판 둘로 이루어진다. 지붕에서는 구 바깥의 장을, 바닥에서는 구 안쪽의 장을 쓴다. 힘이 $z$ 방향이라는 것을 먼저 알고 있으므로
$$
(\overleftrightarrow T\cdot d\vec a)_z=T_{zx}\,da_x+T_{zy}\,da_y+T_{zz}\,da_z
$$
만 계산한다. 지붕에서 $\frac{Q^2}{32\pi\epsilon_0R^2}$, 원판에서 $\frac{Q^2}{64\pi\epsilon_0R^2}$이 나온다.

> [!quote] 내 필기에서 (Sol8 6쪽)
> ∴ $F=\frac{Q^2}{32\pi\epsilon_0R^2}+\frac{Q^2}{64\pi\epsilon_0R^2}$ → "전하밀도가 변하지 않기 때문에 구가 회전한다고 해도
>
> 전기력에 의한 $F$는 변하지 않는다."
>
> ![[em_s8p06_rotate.jpg]]

> [!quote] 내 필기에서 (Sol8 7쪽, Example 8.2)
> \*다른 풀이
>
> ↳ 사실 전하만 들어 있으면 부피를 어떻게 잡아도 동일한 결과를 이끌어낼 수 있는데, 구껍질 절반에 대해
>
> 힘을 계산했던 결과는 다음과 같이 다시 얻을 수 있다.
>
> 빈공간에 대해 계산을 하면
>
> $d\vec a=-r\,dr\,d\theta\,\hat z$ 이고
>
> $T_{zz}$만 필요하므로, $T_{zz}=-\frac{\epsilon_0}{2}\left(\frac{Q}{4\pi\epsilon_0}\frac{r}{r^3}\right)^2$
>
> $r$ ; $R\to\infty$이므로 $R$로 특정불가
>
> ![[em_s8p07_anyvolume.jpg]]

**지금 정리**: 이 풀이의 면은 둥근 지붕을 무한히 먼 곳으로 밀어내고 바닥을 적도 평면 전체로 넓힌 것이다. 먼 곳의 지붕에서는 장이 0으로 가서 힘에 기여하지 않는다. 적도 평면에서는 전기장이 면에 나란해 $E_z=0$이고 $T_{zz}=-\frac{\epsilon_0}{2}E^2$만 남는다. 구 바깥 부분 $r\gt R$의 적분이 앞의 지붕에서 얻은 $\frac{Q^2}{32\pi\epsilon_0R^2}$과 같다. 지붕 위에서 세 성분을 다 하던 계산이 한 줄로 줄어든다.

> [!quote] 내 필기에서 (Sol8 8쪽, Problem 8.3)
> \*자기력을 셈하라고 했고, Ex)8.2의 간단한 풀이를 응용한다면 $T_{zz}$만 계산하여
>
> 풀어낼 수 있다.
>
> ![[em_s8p08_tzzonly.jpg]]

**지금 정리**: 구가 돌면 전기력은 그대로이고 자기력이 더해진다. $T_{ij}$가 전기 부분과 자기 부분의 합이어서 둘을 따로 계산해도 된다. 자기 부분도 적도 평면에서 $T_{zz}$ 하나만 쓴다. 적도 평면에서 자기장은 면에 수직이어서 자기 부분은
$$
T_{zz}=+\frac{1}{2\mu_0}B^2
$$
이고, 부호가 전기 부분과 반대이다. 그래서 전기력은 두 반구를 밀어내고 자기력은 두 반구를 끌어당긴다. 구 안쪽의 자기장은 [[벡터 전위]]에서 구한 $\frac23\mu_0\sigma\omega R\,\hat z$이다.

**함께 볼 노트**: [[텐서의 일반형과 분류]] · [[대칭으로 성분을 지운다]] · [[Poynting 정리]] · [[전자기장의 운동량]]

출처: 강의 자료 8.2절, 풀이 노트 Sol8 4–10쪽

---

**8 보존 법칙** 2/4 · 앞: [[Poynting 정리]] · 다음: [[전자기장의 운동량]]
