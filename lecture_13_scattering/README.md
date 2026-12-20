# Lecture 13 · Classical scattering

## Introduction

How does a beam reveal the interaction potential? A scattering experiment counts particles emerging into a small solid angle. For a uniform incident beam and an axially symmetric target, each annulus of impact parameters contributes to a corresponding band of outgoing directions. Equating the incident and scattered counts converts the geometry of a single collision into a differential cross section.

## Worked Example — Scattering by a hard sphere

For elastic reflection from a fixed hard sphere of radius $R$, the impact parameter is $b=R\cos(\theta/2)$, where $\theta$ measures deflection from the incident direction. The ratio of the annular area to the solid angle is

$$
\frac{d\sigma}{d\Omega}=\frac{b}{\sin\theta}\left\lvert\frac{db}{d\theta}\right\rvert=\frac{R^2}{4}.
$$

Integration over $4\pi$ steradians gives $\sigma=\pi R^2$. The result equals the projected area of the sphere, as every incident ray through that disk strikes the target.

*Further exercise.* Relate impact parameter to deflection angle for a hard sphere. Derive the differential cross section and integrate it to recover the geometric area.

Landau, Lifshitz (1976). *Mechanics*. [`Landau1976`](../references/#landau1976).

Thornton, Marion (2004). *Classical Dynamics of Particles and Systems*. [`Thornton2004`](../references/#thornton2004).

---

[Previous · 12](../lecture_12_kepler/) · [Course index](../) · [Bibliography](../references/) · [Next · 14](../lecture_14_constraints/)
