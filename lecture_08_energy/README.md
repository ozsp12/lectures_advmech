# Lecture 08 · Work, energy and one-dimensional motion

## Introduction

Can a turning point be reached in finite time? An energy diagram identifies the accessible interval of a one-dimensional orbit. To decide whether a particle reaches the boundary in finite time, we must also examine how rapidly its speed vanishes. This distinction separates ordinary turning points from trajectories that approach an unstable equilibrium asymptotically.

## Worked Example — Time to reach a turning point

A particle moving to the right in the potential $U(x)=Fx$, with $F>0$, turns at $x_*=E/F$. Starting a distance $d$ from that point, its remaining travel time follows from $m\dot x^2/2=E-U(x)$,

$$
T=\sqrt{\frac{m}{2F}}\int_{x_*-d}^{x_*}\frac{dx}{\sqrt{x_*-x}}=\sqrt{\frac{2md}{F}}.
$$

The integrand diverges at the endpoint, yet the integral is finite. A quadratic zero of $E-U$ would instead produce a logarithmic divergence.

*Further exercise.* Write the travel time as an integral for a particle in a smooth potential. Compare a simple turning point with approach to a nondegenerate maximum at the critical energy.

Taylor (2005). *Classical Mechanics*. [`Taylor2005`](../references/#taylor2005).

Landau, Lifshitz (1976). *Mechanics*. [`Landau1976`](../references/#landau1976).

---

[Previous · 07](../lecture_07_newton/) · [Course index](../) · [Bibliography](../references/) · [Next · 09](../lecture_09_systems/)
