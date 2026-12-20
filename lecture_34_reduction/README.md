# Lecture 34 · Momentum maps and symmetry reduction

## Introduction

What remains after the rotational symmetry is removed? Symmetry reduction separates a conserved quantity from the freedom to choose a representative of a symmetry orbit. In planar central motion, fixing angular momentum selects a three-dimensional level set in four-dimensional phase space. Identifying points that differ by a rotation then leaves a two-dimensional space of radial states.

## Worked Example — Reduction at fixed angular momentum

For $r>0$, write the symplectic form in canonical polar coordinates. On the level $p_\theta=\ell$, tangent vectors satisfy $dp_\theta=0$, so the restricted form becomes

$$
\left.(dr\wedge dp_r+d\theta\wedge dp_\theta)\right\rvert_{p_\theta=\ell}=dr\wedge dp_r.
$$

The angular direction lies in the kernel of the restricted form. After quotienting by rotations, the remaining pair $(r,p_r)$ is canonical and the energy contains the centrifugal term $\ell^2/(2mr^2)$.

*Further exercise.* Lift planar rotations to the cotangent bundle of the punctured plane. Fix angular momentum, quotient by rotations and compare the reduced Hamiltonian with the radial energy in Lecture 11.

Marsden, Ratiu (1999). *Introduction to Mechanics and Symmetry: A Basic Exposition of Classical Mechanical Systems*. [`Marsden1999`](../references/#marsden1999).

Marsden (1992). *Lectures on Mechanics*. [`Marsden1992`](../references/#marsden1992).

Marsden, Weinstein (1974). *Reduction of Symplectic Manifolds with Symmetry*. [`Marsden1974`](../references/#marsden1974).

---

[Previous · 33](../lecture_33_symplectic/) · [Course index](../) · [Bibliography](../references/) · [Next · 35](../lecture_35_pendulum/)
