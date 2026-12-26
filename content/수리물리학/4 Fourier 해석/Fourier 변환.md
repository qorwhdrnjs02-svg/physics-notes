---
title: "Fourier 변환"
tags:
  - 수리물리학/Fourier
---

> [!abstract] 요지
> Fourier 변환(Fourier transform)은 함수를 위치 대신 파수(진동수)의 함수로 바꾸어 적는 것이다. Fourier 급수에서 구간 길이를 $L\to\infty$로 보내면 $k$가 연속이 되고 합이 적분이 되어 Fourier 변환이 나온다. 변환하면 미분이 곱셈으로 바뀐다.

$$
\tilde f(k)=\int dx\,f(x)\,e^{-ikx},\qquad f(x)=\int\frac{dk}{2\pi}\,\tilde f(k)\,e^{ikx},\qquad\widetilde{f'}(k)=ik\,\tilde f(k)
$$

- **언제 꺼내나**: 선형이고 계수가 상수인 미분방정식을 대수 방정식으로 바꿀 때, 신호를 진동수별로 볼 때, 합성곱을 계산할 때 Fourier 변환을 쓴다.
- **급수에서 변환으로**: 간격 $\delta k=2\pi/L$이 0으로 가면 합 $\frac1L\sum_k$가 적분 $\int\frac{dk}{2\pi}$로 바뀐다. 완비성은
  $$
  \int\frac{dk}{2\pi}e^{ik(x-y)}=\delta(x-y)
  $$
  가 된다.
- **쓰는 순서**:
  1. 방정식 양쪽을 변환한다.
  2. $\partial_x\to ik$로 바꾸어 $\tilde f$에 대해 푼다.
  3. $\tilde f$를 역변환한다. 역변환 적분이 어려우면 표나 [[합성곱 정리]]를 쓴다.
- **성질**: Fourier 변환은 선형이다. 함수를 옮기면 변환에 위상이 붙는다($f(x-a)\to e^{-ika}\tilde f$). 함수를 늘이면 변환은 좁아진다($f(ax)\to\frac{1}{|a|}\tilde f(k/a)$).
- **좁으면 넓다**: $e^{-\gamma|x|}$의 변환은 $\frac{2\gamma}{\gamma^2+k^2}$이다. 위치에서 폭이 $1/\gamma$이면 파수에서의 폭은 $\gamma$이다. Gauss 함수는 변환해도 Gauss 함수이다([[Gauss 적분]]).
- **여러 차원, 시간**: $d$차원 함수는 $e^{-ik\cdot x}$를 곱해 각 좌표에 대해 변환한다. 시간 함수를 변환할 때는 물리 관례에 따라
  $$
  \tilde f(\omega)=\int dt\,f(t)e^{i\omega t}
  $$
  처럼 부호를 반대로 잡는다.
- **검산**: $k=0$에서의 값은 함수를 적분한 값이다.
  $$
  \tilde f(0)=\int f\,dx
  $$
  실수이고 짝인 함수의 변환은 실수이고 짝이다.
- **다른 과목에서**: 단일 슬릿 회절의 원거리 장은 구멍 모양의 Fourier 변환이다($\int e^{-iky\sin\theta}dy$, [[단일 슬릿 회절]]). 통계의 특성함수 $\langle e^{i\theta m}\rangle$는 확률분포의 Fourier 변환이다([[특성함수]]).

## 생각 흐름

**문제에서 쓰인 모양**: 옮기기, 늘이기, 미분에 대한 변환 성질 증명 (문제집 5-8). [[Green 함수]]에서 다시 쓴다.

**함께 볼 노트**: [[Fourier 급수]] · [[합성곱 정리]] · [[Gauss 적분]] · [[단일 슬릿 회절]] · [[특성함수]] · [[Green 함수]] · [[확산 방정식과 Fourier 변환]] · [[파동 묶음]] · [[불확정성 원리]]

출처: 강의자료 4장 4.3절 · 문제집 5 풀이 (아카이브 78–79쪽)

---

**4 Fourier 해석** 3/5 · 앞: [[Fourier 급수]] · 다음: [[합성곱 정리]]
