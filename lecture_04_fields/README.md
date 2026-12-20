# Lecture 04 · Vector fields and conservative forces

## Introduction

Does zero curl guarantee a potential? The work of a force along a curve can depend on both the local derivatives of the force and the topology of its domain. A scalar potential gives a direct test of path independence, since integrating its differential leaves only endpoint values. The converse requires care when the domain contains a hole.

## Worked Example — Work along two paths

In dimensionless coordinates let $\mathbf{F}=(y,x)$. Since $\mathbf{F}\cdot d\mathbf{r}=y\,dx+x\,dy=d(xy)$, the work from the origin to $(2,3)$ along any piecewise smooth curve $C$ is

$$
W=\int_C d(xy)=[xy]_{(0,0)}^{(2,3)}=6.
$$

With the mechanical convention $\mathbf{F}=-\nabla U$, the potential energy is $U=-xy$ up to a constant. A return trip along a different curve cancels the work exactly.

*Further exercise.* Integrate the planar field $(-y,x)/(x^2+y^2)$ around a unit circle. Compare the circulation with the curl away from the origin and identify the missing hypothesis in a potential argument.

Schey (2005). *Div, Grad, Curl, and All That: An Informal Text on Vector Calculus*. [`Schey2005`](../references/#schey2005).

Spivak (1965). *Calculus on Manifolds: A Modern Approach to Classical Theorems of Advanced Calculus*. [`Spivak1965`](../references/#spivak1965).

---

[Previous · 03](../lecture_03_coordinates/) · [Course index](../) · [Bibliography](../references/) · [Next · 05](../lecture_05_tensors/)
