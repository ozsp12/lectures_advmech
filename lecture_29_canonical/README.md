# Lecture 29 · Canonical transformations

## Introduction

Does preserving volume suffice for a canonical map? Canonical coordinates retain the fundamental Poisson brackets, allowing Hamilton’s equations to keep their form after a change of variables. In a single degree of freedom the associated geometric condition is preservation of oriented area. With several pairs of coordinates the relations between different directions carry additional information.

## Worked Example — A canonical rescaling

Suppose a new position variable is $Q=3q$ and seek a conjugate momentum of the form $P=cp$. The canonical bracket fixes the scale factor through

$$
\{Q,P\}=\frac{\partial Q}{\partial q}\frac{\partial P}{\partial p}=3c=1\quad\Longrightarrow\quad P=\frac p3.
$$

The width of a phase rectangle triples and its height falls by a factor of three. The product remains fixed, as does the canonical one-form $P\,dQ=p\,dq$.

*Further exercise.* In two degrees of freedom, double the first coordinate and halve the second while fixing both momenta. Test the Jacobian determinant and the fundamental brackets, then repair the map.

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

Arnold (1989). *Mathematical Methods of Classical Mechanics*. [`Arnold1989`](../references/#arnold1989).

---

[Previous · 28](../lecture_28_poisson/) · [Course index](../) · [Bibliography](../references/) · [Next · 30](../lecture_30_liouville/)
