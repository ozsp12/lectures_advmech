# Lecture 14 · Constraints and virtual work

## Introduction

Which forces disappear in a virtual displacement? An ideal constraint can exert a substantial force while contributing zero virtual work. The admissible virtual displacements are evaluated at a fixed instant and lie tangent to the constraint surface. Projecting the equations onto those directions removes the unknown normal reactions and leaves an equation for the allowed motion.

## Worked Example — A block on a frictionless incline

A block of mass $m$ slides on a fixed frictionless plane inclined at angle $\alpha$ to the horizontal. Taking $s$ positive downhill, the normal reaction is perpendicular to every admissible displacement. D’Alembert’s principle gives

$$
(mg\sin\alpha-m\ddot s)\,\delta s=0\quad\Longrightarrow\quad\ddot s=g\sin\alpha.
$$

At $30^\circ$ the acceleration is $g/2$. The normal equation still determines the reaction $mg\cos\alpha$, which is needed to check contact.

*Further exercise.* For a bead on a fixed smooth hoop, identify the admissible virtual displacements. Project Newton’s law onto the tangent and recover the reaction from the normal equation.

Lanczos (1970). *The Variational Principles of Mechanics*. [`Lanczos1970`](../references/#lanczos1970).

Pars (1965). *A Treatise on Analytical Dynamics*. [`Pars1965`](../references/#pars1965).

---

[Previous · 13](../lecture_13_scattering/) · [Course index](../) · [Bibliography](../references/) · [Next · 15](../lecture_15_variations/)
