# Lecture 24 · Finite rotations and angular velocity

## Introduction

Why does the order of rotations matter? Finite rotations in three dimensions depend on the order of composition. To compare them unambiguously, we hold the laboratory axes fixed, rotate vectors actively and use the right-hand rule. The rightmost matrix acts first, a convention that becomes especially important when connecting rotations to their infinitesimal generators.

## Worked Example — Two successive quarter turns

Let $R_x$ and $R_y$ denote positive quarter turns about the indicated axes. Acting first with $R_y$ takes $\mathbf e_z$ to $\mathbf e_x$, which $R_x$ leaves fixed. Acting first with $R_x$ takes $\mathbf e_z$ to $-\mathbf e_y$. Thus

$$
R_xR_y\mathbf e_z=\mathbf e_x,\qquad R_yR_x\mathbf e_z=-\mathbf e_y.
$$

The two final directions are perpendicular. For infinitesimal rotations the discrepancy first appears at second order in the rotation angles.

*Further exercise.* Compose quarter turns about two fixed perpendicular axes in both orders. Repeat with small angles and identify the first nonzero term in the difference using the matrix commutator.

Arnold (1989). *Mathematical Methods of Classical Mechanics*. [`Arnold1989`](../references/#arnold1989).

Goldstein, Poole, Safko (2002). *Classical Mechanics*. [`Goldstein2002`](../references/#goldstein2002).

---

[Previous · 23](../lecture_23_inertia/) · [Course index](../) · [Bibliography](../references/) · [Next · 25](../lecture_25_euler/)
