# Lecture 12 · The Kepler problem

## Introduction

What fixes the direction of periapsis? Conservation of angular momentum fixes the orbital plane. In the Kepler problem an additional conserved vector fixes a direction within that plane. Its magnitude measures the eccentricity after normalization, and its disappearance for a circle reflects the absence of a distinguished periapsis.

## Worked Example — Eccentricity from the apsidal distances

Consider an ellipse with the attracting center at one focus. The orbit equation $r=p/(1+e\cos\theta)$ gives the nearest and farthest distances at $\theta=0$ and $\pi$. Eliminating the semilatus rectum $p$ yields

$$
e=\frac{r_{\rm a}-r_{\rm p}}{r_{\rm a}+r_{\rm p}}=\frac{5-3}{5+3}=\frac14.
$$

Here the two distances are measured in the same units. Their mean gives the semimajor axis $a=4$, and $a(1-e)=3$ recovers the nearest distance.

*Further exercise.* Differentiate the Laplace–Runge–Lenz vector for an inverse-square attraction. Use its scalar product with the position vector to recover the orbit and interpret the circular limit.

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

Landau, Lifshitz (1976). *Mechanics*. [`Landau1976`](../references/#landau1976).

---

[Previous · 11](../lecture_11_central/) · [Course index](../) · [Bibliography](../references/) · [Next · 13](../lecture_13_scattering/)
