# Lecture 23 · Inertia tensor and principal axes

## Introduction

When are angular momentum and angular velocity parallel? The moment of inertia about a specified axis measures how strongly the mass distribution resists angular acceleration about that axis. The inertia tensor contains this information for all axes through a point. Its eigenvectors identify rotations for which angular velocity and angular momentum are parallel.

## Worked Example — The inertia tensor of two point masses

Place two point masses $m$ at $(a,0,0)$ and $(-a,0,0)$. Their distances from the $x$ axis vanish, and each lies a distance $a$ from the other two axes. All products of inertia vanish, giving

$$
\mathbf I=2ma^2\operatorname{diag}(0,1,1),\qquad \mathbf I(\Omega,\Omega,0)^{\mathsf T}=(0,2ma^2\Omega,0)^{\mathsf T}.
$$

An angular velocity equally inclined to the first two axes produces angular momentum along the second axis alone. The zero eigenvalue reflects the idealization of point masses on a line.

*Further exercise.* Compute the inertia tensor of a uniform rectangular lamina about a corner. Diagonalize its in-plane block and check the square limit using reflection symmetry.

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

Kibble, Berkshire (2004). *Classical Mechanics*. [`Kibble2004`](../references/#kibble2004).

---

[Previous · 22](../lecture_22_modes/) · [Course index](../) · [Bibliography](../references/) · [Next · 24](../lecture_24_rotations/)
