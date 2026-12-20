# Lecture 42 · Ideal fluids and circulation

## Introduction

When does circulation follow a material loop? Circulation measures the line integral of fluid velocity around an oriented closed curve. Vorticity describes local rotation, and Stokes’ theorem relates its flux through a spanning surface to circulation around the boundary. Kelvin’s theorem adds a time-dependent question by asking what happens when the same fluid particles carry the curve along.

## Worked Example — Circulation in rigid rotation

Consider steady rigid rotation $\mathbf v=(-\Omega y,\Omega x,0)$. On a circle of radius $R$ centered on the axis and oriented counterclockwise as viewed from above, the tangential component is $\Omega R$. Thus

$$
\Gamma=\oint_C\mathbf v\cdot d\mathbf r=\int_0^{2\pi}\Omega R^2\,d\theta=2\pi\Omega R^2.
$$

The vorticity is $2\Omega\mathbf e_z$, whose flux through the disk gives the same result. A material circle retains its radius in this flow, so its circulation stays constant.

*Further exercise.* Derive the evolution of circulation for smooth inviscid barotropic flow with conservative body forces. Test the result on steady rigid rotation at constant density.

Batchelor (1967). *An Introduction to Fluid Dynamics*. [`Batchelor1967`](../references/#batchelor1967).

Acheson (1990). *Elementary Fluid Dynamics*. [`Acheson1990`](../references/#acheson1990).

---

[Previous · 41](../lecture_41_fields_action/) · [Course index](../) · [Bibliography](../references/) · [Next · 43](../lecture_43_relativity/)
