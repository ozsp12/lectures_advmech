# Lecture 06 · Configuration manifolds and differential forms

## Introduction

Where do velocities and momenta live? A constraint can curve the space of possible configurations even when the surrounding space is Euclidean. At a given configuration, admissible velocities form a tangent space. A momentum covector assigns a scalar to each such velocity, so its coordinate components must compensate for changes in the components of the velocity.

## Worked Example — A tangent vector at the north pole

For a particle on a sphere of radius $R$, differentiate the constraint along a trajectory and evaluate it at the north pole $\mathbf{r}=(0,0,R)$. The result is

$$
\frac{d}{dt}(\mathbf{r}\cdot\mathbf{r})=2\mathbf{r}\cdot\mathbf{v}=2Rv_z=0.
$$

Any velocity $(u,w,0)$ is admissible there. The one-form $2\,dx-dy$ evaluates to $2u-w$ on that velocity, even though longitude is undefined at the pole.

*Further exercise.* Describe the tangent plane of a sphere by differentiating its defining constraint. In a regular spherical chart, evaluate a one-form on a tangent vector and check invariance under a coordinate rescaling.

Lee (2013). *Introduction to Smooth Manifolds*. [`Lee2013`](../references/#lee2013).

Frankel (2012). *The Geometry of Physics: An Introduction*. [`Frankel2012`](../references/#frankel2012).

Arnold (1989). *Mathematical Methods of Classical Mechanics*. [`Arnold1989`](../references/#arnold1989).

---

[Previous · 05](../lecture_05_tensors/) · [Course index](../) · [Bibliography](../references/) · [Next · 07](../lecture_07_newton/)
