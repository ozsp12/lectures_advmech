# Lecture 15 · Calculus of variations

## Introduction

Why must the endpoints be specified? A variational problem assigns a number to an entire curve. To test stationarity, we compare neighboring curves that obey the same endpoint conditions. Integration by parts transfers a derivative from the arbitrary perturbation to the candidate curve and exposes the boundary term that governs endpoint freedom.

## Worked Example — A curve that minimizes the squared slope integral

Among curves with $y(0)=0$ and $y(1)=2$, consider $J[y]=\int_0^1(y')^2\,dx$. Write $y+\epsilon\eta$ with $\eta(0)=\eta(1)=0$. Differentiating at zero gives

$$
\delta J=2\int_0^1 y'\eta'\,dx=-2\int_0^1y''\eta\,dx=0.
$$

Arbitrary interior perturbations imply $y''=0$, so the endpoints select $y=2x$. The remaining change in the functional is $\epsilon^2\int_0^1(\eta')^2dx$, which proves minimality.

*Further exercise.* Vary the arc length of a planar graph with fixed endpoints. Recover a straight line, then let the final point slide on a vertical line and interpret the boundary term.

Gelfand, Fomin (1963). *Calculus of Variations*. [`Gelfand1963`](../references/#gelfand1963).

Lanczos (1970). *The Variational Principles of Mechanics*. [`Lanczos1970`](../references/#lanczos1970).

---

[Previous · 14](../lecture_14_constraints/) · [Course index](../) · [Bibliography](../references/) · [Next · 16](../lecture_16_lagrange/)
