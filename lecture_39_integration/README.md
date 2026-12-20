# Lecture 39 · Symplectic integration

## Introduction

Why do long integrations expose defects in a time stepper? A numerical scheme may approximate each short segment of an orbit accurately while introducing a systematic change in energy over many steps. For a harmonic oscillator, the update matrix reveals such a defect exactly. Its determinant also measures the change in phase area produced by one discrete step.

## Worked Example — Energy growth under forward Euler integration

For $\dot q=p$ and $\dot p=-q$, forward Euler gives $q_1=q_0+hp_0$ and $p_1=p_0-hq_0$. Expanding the energy cancels the mixed terms and leaves

$$
H_1=\tfrac12(q_1^2+p_1^2)=(1+h^2)H_0,\qquad H_N=(1+h^2)^N H_0.
$$

With $h=0.1$, one hundred steps multiply the energy by about $2.70$. The exact flow preserves energy, so this growth comes entirely from the update rule.

*Further exercise.* Compare forward Euler and velocity Verlet for a unit oscillator over one hundred periods. Derive both update determinants and plot energy error at two step sizes.

Hairer, Lubich, Wanner (2006). *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*. [`Hairer2006`](../references/#hairer2006).

Leimkuhler, Reich (2004). *Simulating Hamiltonian Dynamics*. [`Leimkuhler2004`](../references/#leimkuhler2004).

Marsden, West (2001). *Discrete Mechanics and Variational Integrators*. [`Marsden2001`](../references/#marsden2001).

---

[Previous · 38](../lecture_38_chaos/) · [Course index](../) · [Bibliography](../references/) · [Next · 40](../lecture_40_waves/)
