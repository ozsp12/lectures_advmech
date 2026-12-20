# Lecture 25 · Euler equations and torque-free motion

## Introduction

Why is rotation about the intermediate axis unstable? A freely rotating body conserves its angular momentum in an inertial frame, yet its components along the body axes can vary. Euler’s equations describe that variation through the three principal moments. Linearization about a steady rotation reveals whether small transverse components oscillate or grow.

## Worked Example — Instability about the intermediate axis

Choose principal moments $(I_1,I_2,I_3)=(2,3,4)I_0$ and angular velocity $(u,\Omega,w)$ with small $u,w$. Keeping first-order terms in the torque-free equations gives

$$
\dot u=-\frac{\Omega}{2}w,\qquad \dot w=-\frac{\Omega}{4}u,\qquad \ddot u=\frac{\Omega^2}{8}u.
$$

A growing solution has rate $\lvert\Omega\rvert/\sqrt{8}$. The positive coefficient in the second-order equation identifies the instability of rotation about the intermediate axis.

*Further exercise.* Linearize the body-frame equations about each principal rotation for three distinct moments of inertia. Compute the growth rate for the unstable case.

Landau, Lifshitz (1976). *Mechanics*. [`Landau1976`](../references/#landau1976).

Arnold (1989). *Mathematical Methods of Classical Mechanics*. [`Arnold1989`](../references/#arnold1989).

---

[Previous · 24](../lecture_24_rotations/) · [Course index](../) · [Bibliography](../references/) · [Next · 26](../lecture_26_top/)
