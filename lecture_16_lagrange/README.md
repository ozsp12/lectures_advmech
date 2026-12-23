# Lecture 16 · Hamilton’s principle and Lagrange equations

## Introduction

Why does the action need only be stationary? Hamilton’s principle selects trajectories for which the first variation of the action vanishes under fixed-endpoint perturbations. For a mechanical system with kinetic energy quadratic in velocity, the resulting equation balances the rate of change of generalized momentum against the coordinate derivative of the Lagrangian.

## Worked Example — A mass on a spring

For a mass attached to a spring, take $L=m\dot x^2/2-kx^2/2$. The momentum is $m\dot x$ and the coordinate derivative is $-kx$. Substitution into the Euler–Lagrange equation gives

$$
\frac{d}{dt}\frac{\partial L}{\partial\dot x}-\frac{\partial L}{\partial x}=m\ddot x+kx=0.
$$

For release from rest at $x=A$, the solution is $x(t)=A\cos(\sqrt{k/m}\,t)$. Stationarity alone leaves open the sign of the second variation over a given time interval.

*Further exercise.* Derive the oscillator equation from the action. Test its second variation with a half-sine perturbation vanishing at both endpoints as the time interval crosses half a period.

## Notas de aula e simulações

Os dois estudos abaixo complementam o exemplo introdutório. Cada pasta contém uma nota de aula em português, uma apresentação Beamer estática com equações numeradas, os respectivos arquivos LaTeX, a bibliografia BibTeX, uma simulação interativa em HTML, vídeos e verificações numéricas em Python. As figuras e os dados necessários à reprodução estão reunidos em `assets/`, sem arquivos compactados redundantes.

| Estudo | Conteúdo | Nota de aula | Beamer |
|---|---|---|---|
| [Uma partícula em um anel preso a molas](spring_mounted_ring/) | Vínculo móvel, equações de Euler–Lagrange acopladas, pequenas oscilações, modos normais e conservação de energia. | [PDF](spring_mounted_ring/lecture_01_ring.pdf) | [PDF](spring_mounted_ring/Ring_Beamer.pdf) |
| [Movimento em um potencial helicoidal](helical_potential/) | Coordenadas cilíndricas, simetria helicoidal, teorema de Noether, coordenadas cíclicas e órbitas exatas e perturbadas. | [PDF](helical_potential/lecture_02_helix.pdf) | [PDF](helical_potential/Helix_Beamer.pdf) |

Hand, Finch (1998). *Analytical Mechanics*. [`Hand1998`](../references/#hand1998).

José, Saletan (1998). *Classical Dynamics: A Contemporary Approach*. [`Jose1998`](../references/#jose1998).

Hamilton (1834). *On a General Method in Dynamics*. [`Hamilton1834`](../references/#hamilton1834).

---

[Previous · 15](../lecture_15_variations/) · [Course index](../) · [Bibliography](../references/) · [Next · 17](../lecture_17_multipliers/)
