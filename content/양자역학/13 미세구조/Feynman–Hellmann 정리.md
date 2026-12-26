---
title: "Feynman–Hellmann 정리"
tags:
  - 양자역학/미세구조
---

> [!abstract] 요지
> Feynman–Hellmann 정리에 따르면, 해밀토니안이 어떤 매개변수 $\lambda$에 의존하면, 에너지를 $\lambda$로 미분한 값은 $\partial H/\partial\lambda$의 기대값과 같다. $\lambda$를 잘 고르면 원하는 기대값이 미분 한 번으로 나온다.

$$
\frac{\partial E_n}{\partial\lambda}=\left\langle\psi_n\left|\frac{\partial H}{\partial\lambda}\right|\psi_n\right\rangle
$$

- **증명**: $\lambda$를 $d\lambda$만큼 바꾸면 해밀토니안이 $\frac{\partial H}{\partial\lambda}d\lambda$만큼 변한다. 이 변화를 작은 섭동으로 보고 [[비축퇴 섭동론]]의 1차 공식을 쓴다.
- **조화진동자**: $\lambda=\omega$로 두면
  $$
  \langle x^2\rangle=\frac{(n+\frac12)\hbar}{m\omega},\qquad \langle V\rangle=\frac12E_n
  $$
- **$\langle1/r\rangle$**: $\lambda=\frac{e^2}{4\pi\epsilon_0}$로 두면
  $$
  \frac{\partial H}{\partial\lambda}=-\frac1r,\qquad E_n=-\frac{m\lambda^2}{2\hbar^2n^2}
  $$
  그래서
  $$
  \langle1/r\rangle=\frac{1}{n^2a}
  $$
- **$\langle1/r^2\rangle$**: $\lambda=l$로 두면
  $$
  \frac{\partial H}{\partial l}=\frac{\hbar^2(2l+1)}{2mr^2}
  $$
  $n=N+l+1$에서 $N$을 고정하고 미분하면
  $$
  \frac{\partial E_n}{\partial l}=-\frac{2E_n}{n}
  $$
  이므로
  $$
  \langle1/r^2\rangle=\frac{1}{n^3(l+\frac12)a^2}
  $$
- **$\langle1/r^3\rangle$**: Kramers 관계를 쓰면 이 기대값은
  $$
  \frac{1}{l(l+\frac12)(l+1)n^3a^3}
  $$
  이다. 수업에서는 Kramers 관계를 증명하지 않고 결과만 썼다.
- **쓰이는 곳**: $\langle1/r\rangle$과 $\langle1/r^2\rangle$은 [[상대론 보정]]에, $\langle1/r^3\rangle$은 [[스핀-궤도 결합]]에 들어간다.

## 생각 흐름

> [!quote] 내 필기에서 (70쪽)
> 우리가 필요한 것은 두개의 기대값 $\langle\frac1r\rangle$과 $\langle\frac{1}{r^2}\rangle$이다.
>
> → 파인만-헬만 공식은 $\frac{\partial E_n}{\partial\lambda}=\langle\frac{\partial H}{\partial\lambda}\rangle$
>
> 라서, 오른쪽에 어떤 연산자의 기대값이 나올지는 $\lambda$를 뭘로 고르냐로 정해진다.
>
> 그래서 원하는 연산자가 튀어나오도록 $\lambda$를 고르려 하는 것이고
>
> ![[qm_p70_fh_choice.jpg]]

**지금 정리**: $l$로 미분할 때 헷갈리기 쉬운 곳이 하나 있다. $E_n$은 겉으로는 $n$에만 의존하지만 $n=N+l+1$이어서 $l$이 숨어 있다.

**함께 볼 노트**: [[사다리 연산자로 기댓값 구하기]]

출처: 필기 69–71쪽

---

**13 미세구조** 2/5 · 앞: [[상대론 보정]] · 다음: [[스핀-궤도 결합]]
