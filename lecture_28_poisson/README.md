# Lecture 28 · Poisson brackets and generators

## Introduction

How does angular momentum generate rotations? Poisson brackets express the infinitesimal change of a phase-space observable under a canonical transformation. The Hamiltonian generates time evolution, while angular momentum generates rotations. Fixing the order of the arguments is essential because exchanging them reverses the direction of the transformation.

## Worked Example — An infinitesimal rotation about the vertical axis

Use $\delta f=\epsilon\{f,G\}$ and choose $G=L_z=xp_y-yp_x$. Since the bracket of a coordinate with $G$ differentiates $G$ with respect to the corresponding momentum,

$$
\delta x=\epsilon\frac{\partial L_z}{\partial p_x}=-\epsilon y,\qquad \delta y=\epsilon\frac{\partial L_z}{\partial p_y}=\epsilon x.
$$

At $(1,0)$ the displacement is $(0,\epsilon)$, as expected for a positive rotation. The first-order change of $x^2+y^2$ vanishes everywhere.

*Further exercise.* Compute the brackets of the third angular momentum component with Cartesian positions and momenta. Recover the infinitesimal rotation and check closure of the angular momentum algebra.

José, Saletan (1998). *Classical Dynamics: A Contemporary Approach*. [`Jose1998`](../references/#jose1998).

Dirac (1964). *Lectures on Quantum Mechanics*. [`Dirac1964`](../references/#dirac1964).

---

[Previous · 27](../lecture_27_hamilton/) · [Course index](../) · [Bibliography](../references/) · [Next · 29](../lecture_29_canonical/)
