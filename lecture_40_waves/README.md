# Lecture 40 · From coupled masses to the wave equation

## Introduction

How does a lattice acquire a continuum limit? A chain of coupled masses supports waves whose propagation speed depends on wavelength. The continuum description emerges when the displacement varies slowly over one lattice spacing and the parameters are scaled to keep the mass per unit length finite. This limit connects the normal modes of a discrete system to the wave equation.

## Worked Example — Wave speed in the continuum limit

Let adjacent masses be separated by $a$, each with mass $\mu a$, and let the string tension be $T$. For small transverse displacements $y_j$, the linearized force balance gives

$$
\ddot y_j=\frac{T}{\mu}\frac{y_{j+1}-2y_j+y_{j-1}}{a^2}\quad\longrightarrow\quad y_{tt}=\frac{T}{\mu}y_{xx}.
$$

The centered difference approaches the spatial second derivative for a smooth displacement. With $T=100\,\mathrm{N}$ and $\mu=0.04\,\mathrm{kg/m}$ the long-wave speed is $\sqrt{T/\mu}=50\,\mathrm{m/s}$.

*Further exercise.* Derive the dispersion relation for a periodic chain. Keep linear density and tension fixed as spacing decreases and compare phase and group velocities at long wavelengths.

Crawford (1968). *Waves*. [`Crawford1968`](../references/#crawford1968).

French (1971). *Vibrations and Waves*. [`French1971W`](../references/#french1971w).

---

[Previous · 39](../lecture_39_integration/) · [Course index](../) · [Bibliography](../references/) · [Next · 41](../lecture_41_fields_action/)
