# Lecture 19 · Cyclic coordinates and Routh reduction

## Introduction

Why can direct substitution of a conserved momentum give the wrong force? When an angle is cyclic, its conjugate momentum is constant. Eliminating the angular velocity at fixed momentum changes which variables are held fixed during variation. A partial Legendre transform, called the Routhian in the convention used here, supplies the reduced variational principle for the remaining coordinates.

## Worked Example — Eliminating a cyclic angle

Take $L=m(\dot r^2+r^2\dot\theta^2)/2-U(r)$ and fix $\ell=mr^2\dot\theta$. Subtract the momentum–velocity product before substituting $\dot\theta=\ell/(mr^2)$. This gives

$$
\mathcal R=L-\ell\dot\theta=\frac{m\dot r^2}{2}-U(r)-\frac{\ell^2}{2mr^2}.
$$

The radial equation is $m\ddot r=-U'(r)+\ell^2/(mr^3)$. The positive centrifugal term agrees with the effective potential in [Lecture 11](../lecture_11_central/).

*Further exercise.* Eliminate the polar angle in a central potential using a partial Legendre transform. Compare the radial equation with direct substitution in the Lagrangian and identify the sign difference.

Whittaker (1937). *A Treatise on the Analytical Dynamics of Particles and Rigid Bodies*. [`Whittaker1937`](../references/#whittaker1937).

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

---

[Previous · 18](../lecture_18_noether/) · [Course index](../) · [Bibliography](../references/) · [Next · 20](../lecture_20_rolling/)
