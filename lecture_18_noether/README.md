# Lecture 18 · Continuous symmetries and Noether’s theorem

## Introduction

What changes when the Lagrangian acquires a total derivative? A continuous symmetry relates nearby histories of a mechanical system. Noether’s theorem associates a conserved quantity with such a transformation, including cases in which the Lagrangian changes by a total time derivative. Spatial translations provide a direct way to see how an interaction can redistribute momentum while preserving its sum.

## Worked Example — Momentum conservation for two interacting particles

Let two particles interact through $U(x_1-x_2)$. A common displacement leaves the separation unchanged. Adding the Euler–Lagrange equations for their momenta gives

$$
\frac{d}{dt}(p_1+p_2)=-\frac{\partial U}{\partial x_1}-\frac{\partial U}{\partial x_2}=-U'+U'=0.
$$

The two forces cancel because the separation responds with opposite signs to the two coordinate derivatives. Each momentum can vary even though their sum is constant.

*Further exercise.* Apply an infinitesimal Galilean boost to the free-particle action. Retain the boundary term and derive the conserved boost charge. Compare with spatial translation invariance.

Noether (1971). *Invariant Variation Problems*. [`Noether1971`](../references/#noether1971).

José, Saletan (1998). *Classical Dynamics: A Contemporary Approach*. [`Jose1998`](../references/#jose1998).

---

[Previous · 17](../lecture_17_multipliers/) · [Course index](../) · [Bibliography](../references/) · [Next · 19](../lecture_19_routh/)
