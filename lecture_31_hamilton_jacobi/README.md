# Lecture 31 · Hamilton–Jacobi theory

## Introduction

How does one scalar function encode a family of trajectories? The Hamilton–Jacobi equation encodes a family of trajectories in a scalar function whose coordinate derivatives give the canonical momenta. For an autonomous system, separating the time dependence introduces the energy as a parameter. Differentiating a complete integral with respect to its parameters then recovers the constants that label individual paths.

## Worked Example — Free motion from Hamilton’s principal function

For a free particle on a line, take $S(x,t;p)=px-p^2t/(2m)$ with constant parameter $p$. Its derivatives satisfy $\partial_t S+(\partial_x S)^2/(2m)=0$. Holding the conjugate integration constant fixed gives

$$
\frac{\partial S}{\partial p}=x-\frac{p}{m}t=x_0\quad\Longrightarrow\quad x(t)=x_0+\frac{p}{m}t.
$$

The parameter $p$ sets the slope of the trajectory, while $x_0$ sets its intercept. Both constants emerge from the same generating function.

*Further exercise.* Separate the time-independent equation for a free particle in polar coordinates. Differentiate the characteristic function with respect to angular momentum and recover a straight line.

Hamilton (1834). *On a General Method in Dynamics*. [`Hamilton1834`](../references/#hamilton1834).

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

---

[Previous · 30](../lecture_30_liouville/) · [Course index](../) · [Bibliography](../references/) · [Next · 32](../lecture_32_actions/)
