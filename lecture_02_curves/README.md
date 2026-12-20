# Lecture 02 · Curves and moving frames

## Introduction

How can a particle accelerate at constant speed? A speedometer records how rapidly arc length accumulates along a trajectory. The direction of travel is carried separately by the unit tangent. Differentiating the product of speed and tangent splits acceleration into a tangential part and a normal part, which can be measured even when the speedometer reading stays fixed.

## Worked Example — Acceleration at constant speed

Consider a particle tracing a circle of radius $R$ at constant angular speed $\omega$. Twice differentiating $\mathbf{r}(t)=R(\cos\omega t,\sin\omega t)$ gives

$$
\mathbf{a}=-\omega^2\mathbf{r},\qquad \lVert\mathbf{a}\rVert=\omega^2R=\frac{v^2}{R}.
$$

At $6\,\mathrm{m/s}$ on a circle of radius $3\,\mathrm{m}$, the acceleration is $12\,\mathrm{m/s^2}$ toward the center. The curvature $1/R$ accounts for the entire acceleration.

*Further exercise.* Parametrize a circular helix. Compute its unit tangent, curvature and torsion, then recover the acceleration at constant speed. Check the circular limit.

do Carmo (1976). *Differential Geometry of Curves and Surfaces*. [`Carmo1976`](../references/#carmo1976).

Boas (2006). *Mathematical Methods in the Physical Sciences*. [`Boas2006`](../references/#boas2006).

---

[Previous · 01](../lecture_01_vectors/) · [Course index](../) · [Bibliography](../references/) · [Next · 03](../lecture_03_coordinates/)
