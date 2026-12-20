# Lecture 20 · Nonholonomic constraints

## Introduction

Can a rolling constraint be integrated into a position constraint? A wheel can roll along its heading and turn about a vertical axis, while the no-slip condition forbids an instantaneous sideways velocity. The order in which these admissible motions are performed affects the final position. This dependence on the path is the essential geometric feature of the rolling constraint.

## Worked Example — Rolling and turning in different orders

Start at the origin facing the positive $x$ axis. Rolling a distance $s$ and then turning through $\alpha$ leaves the center at $(s,0)$. Reversing the order leaves it at $(s\cos\alpha,s\sin\alpha)$. The second endpoint relative to the first is

$$
\Delta\mathbf{r}=s(\cos\alpha-1,\sin\alpha)\simeq s(-\alpha^2/2,\alpha).
$$

Both sequences produce the same final heading and wheel spin. For a small turn the leading difference is lateral, with magnitude approximately $s\lvert\alpha\rvert$.

*Further exercise.* Write the no-slip constraints for an upright disk with variable heading. Compare a short roll followed by a turn with the reverse sequence and compute the leading displacement difference.

Bloch (2003). *Nonholonomic Mechanics and Control*. [`Bloch2003`](../references/#bloch2003).

Marsden, Ratiu (1999). *Introduction to Mechanics and Symmetry: A Basic Exposition of Classical Mechanical Systems*. [`Marsden1999`](../references/#marsden1999).

---

[Previous · 19](../lecture_19_routh/) · [Course index](../) · [Bibliography](../references/) · [Next · 21](../lecture_21_oscillator/)
