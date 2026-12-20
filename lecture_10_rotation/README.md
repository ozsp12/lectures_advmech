# Lecture 10 · Noninertial frames

## Introduction

Why does a freely moving object curve on a rotating platform? A rotating observer continually changes the directions used to resolve a vector. Consequently, even a point fixed in an inertial laboratory appears to accelerate relative to a rotating platform. The distinction between the acceleration of a physical point and the derivatives of its rotating coordinates is essential when interpreting inertial forces.

## Worked Example — A stationary marker seen from a rotating platform

Take a laboratory marker at $(R,0)$ and rotate the axes counterclockwise at constant rate $\Omega$. Projecting the marker onto the rotating axes gives

$$
\mathbf{r}'(t)=R(\cos\Omega t,-\sin\Omega t),\qquad \ddot{\mathbf{r}}'=-\Omega^2\mathbf{r}'.
$$

In the rotating equation the outward centrifugal acceleration is $\Omega^2\mathbf{r}'$ and the Coriolis contribution is $-2\Omega^2\mathbf{r}'$. Their sum reproduces the apparent inward acceleration without any physical force on the marker.

*Further exercise.* Derive the acceleration transformation for a uniformly rotating frame. Express an inertial straight line through the rotation axis in rotating coordinates and check every term.

Morin (2008). *Introduction to Classical Mechanics: With Problems and Solutions*. [`Morin2008`](../references/#morin2008).

Taylor (2005). *Classical Mechanics*. [`Taylor2005`](../references/#taylor2005).

---

[Previous · 09](../lecture_09_systems/) · [Course index](../) · [Bibliography](../references/) · [Next · 11](../lecture_11_central/)
