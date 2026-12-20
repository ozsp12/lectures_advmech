# Lecture 27 · Legendre transform and Hamilton equations

## Introduction

When can momentum replace velocity? The Legendre transform replaces velocities by their conjugate momenta when the momentum–velocity relation can be inverted locally. The resulting Hamiltonian generates a pair of first-order equations for each degree of freedom. A term linear in velocity is particularly instructive because it shifts the momentum without changing the quadratic part of the kinetic energy.

## Worked Example — A constant shift in canonical momentum

For a one-dimensional Lagrangian $L=m\dot x^2/2+a\dot x-U(x)$ with constant $a$, the momentum is $p=m\dot x+a$. Solving for velocity and substituting into the transform gives

$$
H=p\dot x-L=\frac{(p-a)^2}{2m}+U(x).
$$

Hamilton’s equations give $\dot x=(p-a)/m$ and $\dot p=-U'(x)$. The acceleration is independent of $a$, as expected since $a\dot x$ is a total derivative.

*Further exercise.* Transform the Lagrangian of a charged particle in a prescribed electromagnetic field. Compare canonical and mechanical momentum and derive the velocity equation.

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

Calkin (1996). *Lagrangian and Hamiltonian Mechanics*. [`Calkin1996`](../references/#calkin1996).

---

[Previous · 26](../lecture_26_top/) · [Course index](../) · [Bibliography](../references/) · [Next · 28](../lecture_28_poisson/)
