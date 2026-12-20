# Lecture 17 · Lagrange multipliers and reactions

## Introduction

When does a particle lose contact with a surface? A Lagrange multiplier retains information about a constraint force that would disappear if we eliminated the constrained coordinate. Its numerical value depends on the normalization of the constraint. For a surface that can push but cannot pull, the sign of the physical reaction determines whether the constrained solution remains admissible.

## Worked Example — The support force on a resting mass

Take the upward coordinate $z$ of a mass on a horizontal table and use $L=m\dot z^2/2-mgz+\lambda z$. Variation with respect to $\lambda$ imposes $z=0$. The vertical equation then gives

$$
m\ddot z=-mg+\lambda,\qquad \ddot z=0\quad\Longrightarrow\quad\lambda=mg.
$$

The multiplier equals the upward support force in this convention. Replacing the constraint term by $2\lambda z$ halves the multiplier while leaving the force unchanged.

*Further exercise.* Release a particle from rest just off the top of a smooth sphere. Find the normal force with a multiplier and take the limiting release angle to zero to locate detachment.

Taylor (2005). *Classical Mechanics*. [`Taylor2005`](../references/#taylor2005).

Fowles, Cassiday (2005). *Analytical Mechanics*. [`Fowles2005`](../references/#fowles2005).

---

[Previous · 16](../lecture_16_lagrange/) · [Course index](../) · [Bibliography](../references/) · [Next · 18](../lecture_18_noether/)
