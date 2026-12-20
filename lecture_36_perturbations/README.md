# Lecture 36 · Perturbation theory and resonances

## Introduction

Why does a small correction grow with time? A weak nonlinear force can alter the frequency of an oscillation by a small amount per cycle. Over many periods the accumulated phase error makes an expansion around the unperturbed frequency unreliable. The method of strained coordinates incorporates the frequency correction directly into the time variable.

## Worked Example — Frequency shift from a cubic restoring force

Consider the dimensionless equation $\ddot x+x+\epsilon x^3=0$ with $\lvert\epsilon\rvert A^2\ll1$. Insert the leading harmonic $A\cos(\omega t)$ and use $\cos^3 u=(3\cos u+\cos3u)/4$. Cancelling the fundamental harmonic gives

$$
1-\omega^2+\frac34\epsilon A^2=0\quad\Longrightarrow\quad\omega=1+\frac38\epsilon A^2+O(\epsilon^2).
$$

A positive cubic coefficient increases the frequency. The third harmonic still contributes to the waveform, but it produces no resonant forcing at this order.

*Further exercise.* Add a weak cubic restoring force to an oscillator. Identify the secular term in a regular expansion and remove it by correcting the frequency at fixed amplitude.

Nayfeh (1973). *Perturbation Methods*. [`Nayfeh1973`](../references/#nayfeh1973).

Bender, Orszag (1978). *Advanced Mathematical Methods for Scientists and Engineers*. [`Bender1978`](../references/#bender1978).

---

[Previous · 35](../lecture_35_pendulum/) · [Course index](../) · [Bibliography](../references/) · [Next · 37](../lecture_37_three_body/)
