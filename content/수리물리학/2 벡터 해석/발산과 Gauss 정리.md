---
title: "발산과 Gauss 정리"
tags:
  - 수리물리학/벡터해석
---

> [!abstract] 요지
> 발산(divergence)은 한 점에서 벡터장이 뿜어져 나오는 정도이다. Gauss 정리는 닫힌 곡면을 빠져나가는 선속이 그 안의 발산을 모두 더한 값과 같다는 정리이다. 발산은 원천이 있는지를 점마다 알려 주고, 선속은 영역 전체에 원천이 얼마나 있는지를 알려 준다.

$$
\nabla\cdot u=\partial_iu^i,\qquad\oint_{\partial V}dS\cdot u=\int_VdV\,\nabla\cdot u
$$

- **언제 꺼내나**: 원천과 흡수가 어디 있는지 볼 때, 곡면 적분을 부피 적분으로 (또는 거꾸로) 바꾸어 계산을 쉽게 할 때 Gauss 정리를 쓴다. 대칭이 높으면 Gauss 법칙으로 장을 바로 구한다.
- **선속**: 선속은 곡면 조각마다 장의 법선 성분에 조각의 넓이를 곱한 $u\cdot\hat n\,\delta S$를 모두 더한 값이다. 곡면을 $r(s,t)$로 매개화하면 면적 요소는 다음과 같다.
  $$
  dS=(\partial_sr\times\partial_tr)\,ds\,dt
  $$
- **쓰는 순서**:
  1. 곡면이 닫혀 있는지 본다. 곡면이 열려 있으면 뚜껑을 덮어 닫고, 나중에 뚜껑을 지나는 선속을 뺀다.
  2. $\nabla\cdot u$를 구한다.
  3. 대칭에 맞는 좌표를 골라 $\nabla\cdot u$를 부피 적분한다.
- **왜 성립하나**: 작은 상자에서 마주 보는 두 면의 선속 차가 $\partial_xu^x\,\delta V$이다. 상자를 쌓으면 맞닿은 안쪽 면의 선속은 서로 지워지고 바깥 면의 선속만 남는다.
- **Gauss 법칙**: 전기장의 Gauss 법칙은
  $$
  \oint dS\cdot E=Q/\epsilon_0
  $$
  이고, 이 법칙의 국소형은
  $$
  \nabla\cdot E=\rho/\epsilon_0
  $$
  이다. 점전하의 장 $E\propto\hat r/r^2$는 원점을 빼면 발산이 0이고, 모든 원천이 원점에 몰려 있다.
- **Laplace 연산자**: Laplace 연산자는 기울기장의 발산이다.
  $$
  \Delta f=\nabla\cdot\nabla f=\partial_i\partial_if
  $$
  Gauss 법칙의 국소형에 $E=-\nabla\phi$를 넣으면 다음 식을 얻는다.
  $$
  \Delta\phi=-\rho/\epsilon_0
  $$
- **연속 방정식**: 보존되는 양의 밀도 $\rho$와 흐름 $j$는 $\partial_t\rho+\nabla\cdot j=0$을 만족한다. 흐름이 밖으로 나가면($\nabla\cdot j>0$) 그 자리의 밀도가 줄어든다.
- **검산**: 자주 쓰는 값은 $\nabla\cdot r=d$ ($d$차원)와 다음 식이다.
  $$
  \nabla\cdot(r^n\hat r)=(n+2)r^{n-1}\quad(\text{3차원})
  $$
  둘째 식은 $n=-2$에서 0이 된다.
- **다른 과목에서**: 진공의 Maxwell 방정식 $\nabla\cdot E=0$에서 전자기파가 횡파라는 결론이 나온다([[전자기 평면파]]).

## 생각 흐름

문제집 2-11은 지름 방향으로 $1/r^2$처럼 줄어드는 장의 발산을 구하고 그 뜻을 묻는다.

> [!quote] 내 풀이에서 (문제집 2-11, 아카이브 34쪽)
> ∴ $r>0$ 에 대해 Source에서 나가는 만큼 sink 하며 즉, Source나 sink는 오로지 원점에서만 존재할 수 있다. 그 외 공간에서는 단순히 흐름만 전달된다
>
> ![[mp1_a34_radial_source.jpg]]

**지금 정리**: $1/r^2$ 장은 원점 밖 어디서나 발산이 0이다. 그래도 원점을 감싼 구면의 선속은 0이 아니므로, 원천은 원점 한 점에 몰려 있다. 이 원천이 점전하이고, 뒤에서는 점전하 장의 발산을 δ 함수로
$$
\nabla\cdot(\hat r/r^2)=4\pi\delta^3(r)
$$
라고 적는다.

문제집 2-12는 전류 밀도 $j$가 밖으로, 안으로 향할 때 전하 밀도 $\rho$가 어떻게 변하는지 묻는다.

> [!quote] 내 풀이에서 (문제집 2-12, 아카이브 35쪽)
> (a) 전류 흐름 벡터가 밖으로 향할 때 i) $\nabla\cdot j>0$ ii) Source iii) $\frac{\partial\rho}{\partial t}<0$
>
> (b) 전류 흐름 벡터가 안으로 향할 때 i) $\nabla\cdot j<0$ ii) Sink iii) $\frac{\partial\rho}{\partial t}>0$
>
> (c) 밀도 증분과 $\nabla\cdot j$ 가 반대 부호를 가지므로 $\partial_t\rho+\nabla\cdot j=0$
>
> ![[mp1_a35_continuity.jpg]]

**지금 정리**: 연속 방정식의 부호는 외우지 않아도, 흐름이 밖으로 나가면 안의 전하가 줄어든다는 것으로 정할 수 있다.

**문제에서 쓰인 모양**: 벡터장의 발산 계산, $\nabla\cdot[(a\cdot r)b]=a\cdot b$ (문제집 2-10). 정육면체와 원통에서 선속을 직접 구해 Gauss 정리와 맞춰 보기, 구대칭 전하의 전기장 (문제집 3-1~3-3).

**함께 볼 노트**: [[회전과 Stokes 정리]] · [[nabla 항등식]] · [[전자기 평면파]] · [[곡선좌표의 미분 연산]] · [[Poisson 방정식과 Green 함수]] · [[확률 흐름]] · [[Gauss 법칙]] · [[Dirac 델타 함수]] · [[전류 밀도와 연속 방정식]]

출처: 강의자료 2장 2.4절 · 문제집 2 풀이 (아카이브 33–35쪽)

---

**2 벡터 해석** 3/5 · 앞: [[기울기와 퍼텐셜]] · 다음: [[회전과 Stokes 정리]]
