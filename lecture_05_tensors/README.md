# Lecture 05 · Linear maps, dual vectors and tensors

## Introduction

How does a covector act on a displacement? A displacement is a vector, while the work done by a specified force defines a linear functional on displacements. An inner product associates these two types of objects. In an orthonormal basis their component arrays coincide, which can obscure the role of the metric when the basis is oblique.

## Worked Example — Lowering an index in an oblique basis

Choose $\mathbf{e}_1=(1,0)$ and $\mathbf{e}_2=(1,1)$ in the Euclidean plane. A vector with coefficients $(1,2)$ in this basis has Cartesian components $(3,2)$. Taking pairwise scalar products of the basis vectors gives

$$
g=\begin{pmatrix}1&1\\1&2\end{pmatrix},\qquad g\begin{pmatrix}1\\2\end{pmatrix}=\begin{pmatrix}3\\5\end{pmatrix}.
$$

The associated covector evaluates on the original vector to give $3+2(5)=13$. This agrees with $3^2+2^2$ in Cartesian coordinates and explains why simply squaring the oblique coefficients would fail.

*Further exercise.* Use the basis $(1,0),(1,1)$ to construct its dual. Express the Euclidean metric in this basis and lower the index of a vector with components $(1,2)$. Check its squared length.

Schutz (1980). *Geometrical Methods of Mathematical Physics*. [`Schutz1980`](../references/#schutz1980).

Frankel (2012). *The Geometry of Physics: An Introduction*. [`Frankel2012`](../references/#frankel2012).

---

[Previous · 04](../lecture_04_fields/) · [Course index](../) · [Bibliography](../references/) · [Next · 06](../lecture_06_manifolds/)
