---
title: "Dirac 델타 함수"
tags:
  - 전기자기학/벡터해석
---

> [!abstract] 요지
> Dirac 델타 함수(Dirac delta function)는 한 점 밖에서는 0이고 적분하면 1인 함수이다. $\hat r/r^2$의 발산을 직접 계산하면 0이지만 발산 정리로는 $4\pi$가 나온다. 이 모순은 모든 발산이 원점 한 점에 모여 있다고 보면 풀린다.

$$
\int f(x)\,\delta(x-a)\,dx=f(a),\qquad
\nabla\cdot\frac{\hat r}{r^2}=4\pi\,\delta^3(\vec r),\qquad
\nabla^2\frac{1}{|\vec r-\vec r\,'|}=-4\pi\,\delta^3(\vec r-\vec r\,')
$$

- **모순**: $\vec v=\hat r/r^2$의 발산을 직접 계산하면 0이다(Problem 1.16). 그런데 반지름 $R$인 구면에서 구한 선속은 0이 아니다.
  $$
  \oint\vec v\cdot d\vec a=4\pi
  $$
  발산의 직접 계산은 $r=0$을 빼고 한 것이다. 발산은 $\vec v$가 무한대로 커지는 원점 한 점에 모두 모여 있다.
- **적분 구간**: $\int f(x)\,\delta(x-a)\,dx$의 적분 구간이 $a$를 포함하지 않으면 적분은 0이다. 델타 함수가 구간 밖에 서 있기 때문이다.
- **척도 바꾸기**:
  $$
  \delta(kx)=\frac{1}{|k|}\delta(x)\quad(\text{Example 1.15})
  $$
- **계단 함수의 도함수**:
  $$
  \frac{d\theta}{dx}=\delta(x)\quad(\text{Problem 1.46})
  $$
- **3차원**: 3차원 델타 함수는 1차원 델타 함수 셋의 곱이다.
  $$
  \delta^3(\vec r)=\delta(x)\delta(y)\delta(z)
  $$
- **쓰이는 곳**: 점전하의 밀도는
  $$
  \rho=q\,\delta^3(\vec r-\vec r\,')
  $$
  [[Gauss 법칙]]의 미분꼴 $\nabla\cdot\vec E=\rho/\epsilon_0$은 위의 둘째 식 덕분에 점전하에서도 성립한다. 양자역학에서는 델타 함수가 [[델타 우물과 Gauss 시험함수]]의 퍼텐셜로 나온다.
- **수리물리학에서**: 1차원 델타 함수의 성질은 [[δ 함수]]에, $1/r^2$ 장의 발산이 원점에 몰려 있다는 같은 모순은 [[발산과 Gauss 정리]]에 있다. 셋째 식은 $\frac{1}{4\pi|\vec r-\vec r\,'|}$이 $-\nabla^2$의 Green 함수라는 뜻이다([[Poisson 방정식과 Green 함수]]).

## 생각 흐름

> [!quote] 내 필기에서 (Sol1 2쪽, Problem 1.16 옆)
> delta function에 의해 모두 해결 가능 \* Ex 1.16
>
> ![[em_s1p02_delta.jpg]]

**지금 정리**: Problem 1.16에서 발산이 0으로 나온 것은 원점을 빼고 계산했기 때문이다. 원점까지 넣은 발산은
$$
\nabla\cdot(\hat r/r^2)=4\pi\delta^3(\vec r)
$$
이고, 이 식으로 모순이 풀린다. 필기의 "Ex 1.16"은 이 식을 써서 같은 적분을 두 가지 방법으로 구하는 예제(Example 1.16)를 가리킨다.

> [!quote] 내 필기에서 (Sol1 27쪽, Example 1.14)
> ※ 주의
>
> → 적분구간에 2가 포함되지 않으면 답은 0.
>
> ![[em_s1p27_delta_range.jpg]]

**지금 정리**: 필기의 "2"는 이 예제에서 델타 함수가 서 있는 점 $x=2$이다. 적분하기 전에 그 점이 구간 안에 있는지부터 본다.

**함께 볼 노트**: [[Gauss 법칙]] · [[Helmholtz 정리]] · [[δ 함수]] · [[발산과 Gauss 정리]] · [[정자기장의 발산과 회전]]

출처: 강의 자료 1.5절, 풀이 노트 Sol1 2쪽, 27–30쪽

---

**1 벡터 해석** 2/3 · 앞: [[구면좌표와 원통좌표의 미분 연산]] · 다음: [[Helmholtz 정리]]
