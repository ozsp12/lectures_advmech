# Lecture 22 · Normal modes and small oscillations

## Introduction

Which inner product makes the modes orthogonal? A normal mode is a collective motion in which all coordinates oscillate at a common frequency with fixed amplitude ratios. Near stable equilibrium the kinetic energy defines a mass matrix and the potential defines a stiffness matrix. The generalized eigenvectors identify displacements for which the restoring acceleration preserves the direction of motion.

## Worked Example — Two masses coupled by three springs

Place two equal masses $m$ between fixed walls using three identical springs of stiffness $k$. An in-phase displacement leaves the middle spring unstretched. For opposite displacements the middle spring stretches by twice the amplitude, so the two frequencies satisfy

$$
\omega_{\rm in}^2=\frac{k}{m},\qquad \omega_{\rm out}^2=\frac{3k}{m}.
$$

The antisymmetric mode oscillates $\sqrt{3}$ times faster. The vectors $(1,1)$ and $(1,-1)$ are orthogonal in the ordinary scalar product because the masses are equal.

*Further exercise.* Connect two unequal masses between fixed walls with three equal springs. Solve the generalized eigenvalue problem and check orthogonality using the mass matrix.

Thornton, Marion (2004). *Classical Dynamics of Particles and Systems*. [`Thornton2004`](../references/#thornton2004).

Landau, Lifshitz (1976). *Mechanics*. [`Landau1976`](../references/#landau1976).

---

[Previous · 21](../lecture_21_oscillator/) · [Course index](../) · [Bibliography](../references/) · [Next · 23](../lecture_23_inertia/)
