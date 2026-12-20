# Lecture 11 · Central forces and effective potentials

## Introduction

What makes a circular orbit stable? A central attraction confines the relative motion to a plane when the angular momentum is nonzero. At fixed angular momentum $\ell$, the angular kinetic energy becomes a function of radius. Adding it to the interaction potential allows us to study circular motion and radial stability with a one-dimensional energy diagram.

## Worked Example — Stability of a circular orbit

For reduced mass $\mu$ and potential $-k/r$ with $k>0$, the effective potential has a stationary point where the attractive and centrifugal terms balance. Differentiation gives

$$
U_{\rm eff}=\frac{\ell^2}{2\mu r^2}-\frac{k}{r},\qquad U_{\rm eff}'(r_0)=0\quad\Longrightarrow\quad r_0=\frac{\ell^2}{\mu k}.
$$

Substitution into the second derivative yields $U_{\rm eff}''(r_0)=k/r_0^3>0$. A small radial displacement therefore produces a restoring force.

*Further exercise.* Reduce a two-body interaction to radial motion. For an attractive force proportional to $r^{-n}$, determine the stability threshold at fixed nonzero angular momentum and examine the marginal case.

Thornton, Marion (2004). *Classical Dynamics of Particles and Systems*. [`Thornton2004`](../references/#thornton2004).

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

---

[Previous · 10](../lecture_10_rotation/) · [Course index](../) · [Bibliography](../references/) · [Next · 12](../lecture_12_kepler/)
