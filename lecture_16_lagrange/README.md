# Lecture 16 · Hamilton’s principle and Lagrange equations

## Introduction

Why does the action need only be stationary? Hamilton’s principle selects trajectories for which the first variation of the action vanishes under fixed-endpoint perturbations. For a mechanical system with kinetic energy quadratic in velocity, the resulting equation balances the rate of change of generalized momentum against the coordinate derivative of the Lagrangian.

## Worked Example — A mass on a spring

For a mass attached to a spring, take $L=m\dot x^2/2-kx^2/2$. The momentum is $m\dot x$ and the coordinate derivative is $-kx$. Substitution into the Euler–Lagrange equation gives

$$
\frac{d}{dt}\frac{\partial L}{\partial\dot x}-\frac{\partial L}{\partial x}=m\ddot x+kx=0.
$$

For release from rest at $x=A$, the solution is $x(t)=A\cos(\sqrt{k/m}\,t)$. Stationarity alone leaves open the sign of the second variation over a given time interval.

*Further exercise.* Derive the oscillator equation from the action. Test its second variation with a half-sine perturbation vanishing at both endpoints as the time interval crosses half a period.

## Complete lecture notes and simulations

The following two extended studies complement the introductory example above. Each directory contains a compiled lecture note, one complete LaTeX source (including its cover and author page), a BibTeX bibliography, a standalone interactive 3D HTML simulation and a Python verification script. A single assets directory per study holds the vector figures and numerical evidence. Each study also includes a ten-slide English Beamer presentation, a complete Beamer source archive, and a 12-second MP4 of the simulation for video lectures.

| Study | Content |
|---|---|
| [A Bead on a Spring-Mounted Ring](spring_mounted_ring/) | Moving constraints, coupled Euler–Lagrange equations, small oscillations, normal modes and numerical energy conservation. |
| [Motion in a Helical Potential](helical_potential/) | Cylindrical coordinates, screw symmetry, Noether's theorem, cyclic coordinates, exact and perturbed orbits, and conserved energy and momentum. |

Hand, Finch (1998). *Analytical Mechanics*. [`Hand1998`](../references/#hand1998).

José, Saletan (1998). *Classical Dynamics: A Contemporary Approach*. [`Jose1998`](../references/#jose1998).

Hamilton (1834). *On a General Method in Dynamics*. [`Hamilton1834`](../references/#hamilton1834).

---

[Previous · 15](../lecture_15_variations/) · [Course index](../) · [Bibliography](../references/) · [Next · 17](../lecture_17_multipliers/)
