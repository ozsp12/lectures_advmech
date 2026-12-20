# Lecture 33 · Symplectic forms and Hamiltonian flows

## Introduction

Which geometric structure distinguishes a Hamiltonian flow? A symplectic form pairs tangent vectors on phase space and assigns an oriented area to each infinitesimal parallelogram. Nondegeneracy allows the differential of a Hamiltonian to determine a unique vector field. The sign convention linking these objects must be specified before extracting the equations of motion.

## Worked Example — The oscillator’s Hamiltonian vector field

Take $\omega=dq\wedge dp$ and define $X_H=a\partial_q+b\partial_p$ by $\iota_{X_H}\omega=dH$. For $H=p^2/(2m)+kq^2/2$, matching coefficients gives

$$
a\,dp-b\,dq=\frac{p}{m}\,dp+kq\,dq\quad\Longrightarrow\quad (a,b)=\left(\frac{p}{m},-kq\right).
$$

The integral curves satisfy $\dot q=a$ and $\dot p=b$. Eliminating momentum recovers $m\ddot q=-kq$, which checks the orientation and sign conventions.

*Further exercise.* Take the exterior derivative of the canonical one-form with a minus sign. Use contraction with this two-form to recover Hamilton’s equations and prove invariance using Cartan’s formula.

Cannas da Silva (2001). *Lectures on Symplectic Geometry*. [`Silva2001`](../references/#silva2001).

Abraham, Marsden (1978). *Foundations of Mechanics*. [`Abraham1978`](../references/#abraham1978).

---

[Previous · 32](../lecture_32_actions/) · [Course index](../) · [Bibliography](../references/) · [Next · 34](../lecture_34_reduction/)
