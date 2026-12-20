# Lecture 30 · Liouville’s theorem and phase-space density

## Introduction

How can a distribution stretch without changing volume? Liouville’s theorem concerns the evolution of an ensemble of initial conditions. Under a smooth Hamiltonian flow, the phase-space density is constant along each trajectory, even when a projection of the ensemble onto position space spreads appreciably. A freely moving cloud isolates the effect of shear from any complication due to forces.

## Worked Example — Shear of a free particle ensemble

For a free particle of mass $m$, the flow maps $(q_0,p_0)$ to $(q_0+tp_0/m,p_0)$. Its area factor is the determinant of the derivative matrix,

$$
\det\frac{\partial(q,p)}{\partial(q_0,p_0)}=\det\begin{pmatrix}1&t/m\\0&1\end{pmatrix}=1.
$$

An initially rectangular cloud of widths $a$ and $b$ becomes a parallelogram of area $ab$. For $t>0$ its position projection has width $a+tb/m$, so spatial spreading is compatible with conservation of phase area.

*Further exercise.* Calculate the divergence of a smooth Hamiltonian vector field. Evolve a small rectangle under free motion and compare its area and position marginal with their initial values.

Arnold (1989). *Mathematical Methods of Classical Mechanics*. [`Arnold1989`](../references/#arnold1989).

Gibbs (1902). *Elementary Principles in Statistical Mechanics: Developed with Especial Reference to the Rational Foundation of Thermodynamics*. [`Gibbs1902`](../references/#gibbs1902).

---

[Previous · 29](../lecture_29_canonical/) · [Course index](../) · [Bibliography](../references/) · [Next · 31](../lecture_31_hamilton_jacobi/)
