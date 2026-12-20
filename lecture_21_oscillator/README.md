# Lecture 21 · Driven and damped oscillations

## Introduction

Do maximum amplitude and maximum absorbed power occur at the same frequency? A sinusoidal force supplies energy to an oscillator at a rate determined by the phase of the velocity relative to the drive. In steady motion the average input balances viscous dissipation. This energy balance offers a useful way to distinguish the frequency of maximum power from the frequency of maximum displacement.

## Worked Example — Power absorbed at resonance

For $m\ddot x+b\dot x+kx=F_0\cos\omega t$ with $b>0$, set $\omega=\sqrt{k/m}$. A trial displacement $x=A\sin\omega t$ makes the inertia and spring terms cancel, leaving

$$
bA\omega=F_0,\qquad \langle P\rangle=b\langle\dot x^2\rangle=\frac{F_0^2}{2b}.
$$

The velocity is in phase with the force, and its amplitude is $F_0/b$. The factor of one half comes from averaging the squared cosine over a cycle.

*Further exercise.* Compute the steady response of a viscously damped spring to harmonic forcing. Find both maxima and determine when the displacement peak moves to zero frequency.

French (1971). *Vibrations and Waves*. [`French1971W`](../references/#french1971w).

Taylor (2005). *Classical Mechanics*. [`Taylor2005`](../references/#taylor2005).

---

[Previous · 20](../lecture_20_rolling/) · [Course index](../) · [Bibliography](../references/) · [Next · 22](../lecture_22_modes/)
