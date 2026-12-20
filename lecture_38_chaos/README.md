# Lecture 38 · Poincaré sections and Hamiltonian chaos

## Introduction

How do invariant curves change near resonance? A Poincaré section samples successive crossings of a surface and allows recurring patterns to be studied through a discrete map. The standard map provides a simple area-preserving model in which elliptic islands and unstable periodic points can coexist. Local stability is determined by the derivative of the map at a periodic point.

## Worked Example — A hyperbolic fixed point of the standard map

Use $p'=p+K\sin q$ and $q'=q+p'$ modulo $2\pi$ in the angle. In the coordinate order $(q,p)$ the derivative at the origin is

$$
D F(0,0)=\begin{pmatrix}1+K&1\\K&1\end{pmatrix},\qquad \det D F=1,\qquad \operatorname{tr}D F=2+K.
$$

At $K=1$ the eigenvalues are $(3\pm\sqrt5)/2$. One expands and the other contracts, so the origin is hyperbolic. This local calculation alone cannot establish global chaos.

*Further exercise.* Iterate the standard map for several kick strengths. Check its area preservation, classify the fixed point at the origin by the trace and compare nearby phase portraits.

Lichtenberg, Lieberman (1992). *Regular and Chaotic Dynamics*. [`Lichtenberg1992`](../references/#lichtenberg1992).

Arnold, Kozlov, Neishtadt (2006). *Mathematical Aspects of Classical and Celestial Mechanics*. [`Arnold2006`](../references/#arnold2006).

Hénon, Heiles (1964). *The Applicability of the Third Integral of Motion: Some Numerical Experiments*. [`Henon1964`](../references/#henon1964).

---

[Previous · 37](../lecture_37_three_body/) · [Course index](../) · [Bibliography](../references/) · [Next · 39](../lecture_39_integration/)
