# Lecture 32 · Action–angle variables and integrability

## Introduction

How does the area of an orbit determine its period? For a periodic orbit in one degree of freedom, the action measures the enclosed phase area divided by $2\pi$. The conjugate angle advances uniformly when the Hamiltonian depends only on the action. The dependence of energy on enclosed area therefore determines how rapidly an orbit is traversed.

## Worked Example — The action of a harmonic oscillator

For an oscillator of mass $m$, angular frequency $\omega$ and energy $E>0$, the phase ellipse has semiaxes $a=\sqrt{2E/(m\omega^2)}$ and $b=\sqrt{2mE}$. Its area immediately gives

$$
J=\frac{1}{2\pi}\oint p\,dq=\frac{\pi ab}{2\pi}=\frac{E}{\omega}.
$$

Solving for energy yields $H(J)=\omega J$. The angle advances at $\dot\theta=dH/dJ=\omega$, independent of amplitude, which is the defining isochronous property of the harmonic oscillator.

*Further exercise.* Integrate momentum around a harmonic oscillator ellipse, dividing by $2\pi$. Express energy in terms of the action and recover the frequency by differentiation.

Arnold (1989). *Mathematical Methods of Classical Mechanics*. [`Arnold1989`](../references/#arnold1989).

Landau, Lifshitz (1976). *Mechanics*. [`Landau1976`](../references/#landau1976).

---

[Previous · 31](../lecture_31_hamilton_jacobi/) · [Course index](../) · [Bibliography](../references/) · [Next · 33](../lecture_33_symplectic/)
