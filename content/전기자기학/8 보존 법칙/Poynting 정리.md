---
title: "Poynting 정리"
tags:
  - 전기자기학/보존법칙
---

> [!abstract] 요지
> Poynting 정리(Poynting's theorem)는 전자기장이 전하에 한 일이 장에 저장된 에너지가 줄어든 양에서 표면으로 빠져나간 에너지를 뺀 값과 같다는 정리이다. Poynting 벡터 $\vec S$는 에너지가 흐르는 방향과 세기를 나타낸다.

$$
\frac{dW}{dt}=-\frac{d}{dt}\int_{\mathcal V}u\,d\tau-\oint_{\mathcal S}\vec S\cdot d\vec a,\qquad u=\frac12\left(\epsilon_0E^2+\frac{1}{\mu_0}B^2\right),\qquad\vec S=\frac{1}{\mu_0}\vec E\times\vec B
$$

- **본보기는 전하 보존**: [[전류 밀도와 연속 방정식]]의
  $$
  \frac{\partial\rho}{\partial t}=-\nabla\cdot\vec J
  $$
  는 "어떤 부피 안의 전하가 줄면 그만큼이 표면으로 나갔다"는 뜻이다. 전하는 전체 양이 보존될 뿐 아니라 자리마다 보존된다. 8장은 에너지, 운동량, 각운동량에 같은 꼴의 식을 세운다.
- **유도**:
  1. 장이 부피 안의 전하에 단위 시간에 하는 일은
     $$
     \frac{dW}{dt}=\int\vec E\cdot\vec J\,d\tau
     $$
     이다. 자기력은 일을 하지 않으므로 $\vec E$만 남는다.
  2. Ampère–Maxwell 식으로 $\vec J$를 장으로 바꾼다.
  3. $\nabla\cdot(\vec E\times\vec B)$의 곱 규칙과 Faraday 법칙으로 정리한다.
- **각 항의 뜻**:
  - $u$: 장의 에너지 밀도이다. [[정전기 에너지]]와 [[자기장의 에너지]]에서 따로 얻은 두 식의 합이다.
  - $\vec S$: 단위 시간에 단위 넓이를 지나는 에너지이다.
  - $\oint\vec S\cdot d\vec a$: 표면으로 빠져나가는 에너지의 흐름이다.
- **미분 꼴**: 전하가 없는 곳에서
  $$
  \frac{\partial u}{\partial t}=-\nabla\cdot\vec S
  $$
  이 성립한다. 이 식은 연속 방정식과 같은 꼴이고, $u$가 $\rho$에, $\vec S$가 $\vec J$에 해당한다. 양자역학의 [[확률 흐름]]도 같은 꼴의 식을 따른다.
- **전류가 흐르는 도선 (Example 8.1)**: 길이 $L$, 반지름 $a$인 도선에 전위차 $V$를 걸면 표면에서 $E=\frac VL$(축 방향), $B=\frac{\mu_0I}{2\pi a}$(둘레 방향)이다. $\vec S$는 크기 $\frac{VI}{2\pi aL}$로 도선의 안쪽을 향한다. 단위 시간에 옆면 전체로 들어오는 에너지는 $VI$이고, 이 값은 Joule 열과 같다.
- **뜻밖인 점**: 에너지는 도선 속을 따라 흘러오지 않는다. 에너지는 도선 바깥의 장을 통해 흘러와서 도선의 옆면으로 들어온다.
- **충전 중인 축전기 (Problem 8.2)**: 두 판 사이의 에너지가 느는 빠르기와, 틈의 옆면으로 들어오는 $\vec S$의 적분이 같다.
- **빛에서**: 전자기파에서 $\vec S$를 시간 평균한 것이 빛의 세기이다([[에너지 밀도와 조도]]).

<iframe src="../../widgets/em_poynting.htm" title="전류가 흐르는 도선으로 들어오는 에너지의 흐름" width="100%" height="470" style="border:0" loading="lazy"></iframe>

*직접 움직여 보기: 도선 표면의 $\vec E$, $\vec B$, $\vec S$를 함께 그린다. 전위차와 저항을 바꾸면 옆면으로 들어오는 에너지와 $VI$가 늘 같다.*

## 생각 흐름

> [!quote] 내 필기에서 (Sol8 1쪽, Example 8.1)
> ∴ $\frac{dW}{dt}=-\int\vec S\cdot d\vec a$
>
> ↳ 같은 양만큼 단위시간에 도선의 표면이 뜨거워지는 현상이 발생하므로 → \*P.
>
> $\int\vec S\cdot d\vec a=\frac{VI}{2\pi aL}\cdot2\pi aL$
>
> $P=VI$.
>
> $=IR^2$
>
> ![[em_s8p01_heat.jpg]]

**지금 정리**: 장이 시간에 따라 바뀌지 않으므로
$$
\frac{d}{dt}\int u\,d\tau=0
$$
이고, 들어온 에너지가 그대로 전하에 한 일이 된다. 그 일은 [[Ohm 법칙]]의 Joule 열
$$
P=VI=I^2R
$$
이다. (필기의 $IR^2$은 $I^2R$을 잘못 적은 것이다.)

**함께 볼 노트**: [[전류 밀도와 연속 방정식]] · [[정전기 에너지]] · [[자기장의 에너지]] · [[에너지 밀도와 조도]] · [[전자기장의 운동량]]

출처: 강의 자료 8.1절, 풀이 노트 Sol8 1–4쪽

---

**8 보존 법칙** 1/4 · 앞: [[Maxwell 방정식]] · 다음: [[Maxwell 변형력 텐서]]
