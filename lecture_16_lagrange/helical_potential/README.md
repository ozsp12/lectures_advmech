# Motion in a Helical Potential

A particle moves in three dimensions under the potential $U=U_0\rho\cos(\varphi-2\pi z/b)$. The lecture develops the Cartesian force field, the cylindrical-coordinate Lagrangian, the Euler–Lagrange equations and the screw symmetry combining a rotation with an axial translation. It derives the associated Noether charge, identifies a cyclic coordinate and contrasts an exact helical orbit with an orbit launched with a perturbed transverse speed. The numerical discussion distinguishes conservation laws from the geometrical appearance of a trajectory.

For $m=1\,\mathrm{kg}$, $U_0=0.6\,\mathrm{N}$, $R=0.6\,\mathrm{m}$ and $b=7.5\,\mathrm{m}$, the positive-frequency exact helix satisfies $\Omega=1\,\mathrm{rad/s}$ and $v=\Omega b/(2\pi)$. The independent Cartesian integration checks the analytical trajectory and the conservation of energy and screw momentum in both runs; the absolute sampled errors in the two invariants remain below $10^{-13}$ in their respective SI units over 120 seconds.

The standalone interactive simulation restores the original rotatable three-dimensional scene, transverse projection, time-series plots, and editable physical parameters and initial conditions. Drag the scene or use the arrow keys while the canvas is focused to rotate the camera. The cyan curve is a constant-phase guide at radius 1 m, rather than a constraint or the exact orbit at radius 0.6 m. An amber marker and trail show the integrated particle trajectory. The exact and perturbed presets reproduce the lecture's initial conditions; additional presets and custom parameters support exploration. The Step 1 s button advances a second of physical time, and Full screen enlarges the 3D canvas. At six seconds the perturbed radius is approximately $0.433\,\mathrm{m}$ and its axial coordinate is $7.458\,\mathrm{m}$.

## Materials

- [Lecture notes (PDF)](lecture_02_helix.pdf)
- [Complete LaTeX source](lecture_02_helix.tex) — includes the preamble, TikZ cover, author page and lecture text
- [BibTeX bibliography](references.bib)
- [Interactive HTML simulation](aula_02_potencial_helicoidal.html) — download and open locally in a browser with JavaScript enabled.
- [Verification script](verify.py) and [assets](assets/) — vector illustrations, JSON verification report and sampled trajectories over the first 12 seconds.

## Beamer presentation for the video lecture

The final presentation (version 3) contains 13 static slides in American English, with one PDF page per slide and no progressive overlays. It derives the Cartesian force, explains Hamilton’s principle and integration by parts, develops the cylindrical conjugate momenta and equations with intermediate steps, derives the conserved Noether charge by two routes, and compares exact and perturbed trajectories. An original multiple-choice practice question connects the symmetry argument to the Brazilian physics graduate entrance examination (EUF). The source archive includes the required figures, rendering code and verification; the MP4 is supplied separately.

- [Beamer slides, version 3 (PDF)](Helix_Beamer_v3.pdf)
- [Beamer source (TeX)](Helix_Beamer_v3.tex) and [complete source archive (ZIP)](Helix_Beamer_v3_sources.zip) — extract the archive and run `pdflatex Helix_Beamer_v3.tex` twice. The archive includes the required figure, simulation code, numerical verification and supplementary linear stability analysis.
- [Simulation video (MP4)](helix_simulation_v2.mp4) — 1920 × 1080, 30 fps, 14 seconds including a two-second pause at physical time 6 s. Play the separate silent video in full screen at slide 11.

## Reproducibility

From this directory, compile the lecture with a standard TeX Live or MiKTeX installation:

```sh
pdflatex lecture_02_helix.tex
bibtex lecture_02_helix
pdflatex lecture_02_helix.tex
pdflatex lecture_02_helix.tex
```

To reproduce the numerical evidence, install NumPy and run:

```sh
python -m pip install numpy
python verify.py
```

The verification uses independent Python implementations of classical fourth-order Runge–Kutta integration with a time step of 1/480 s. The CSV files sample the first 12 seconds at 60 Hz; the [JSON report](assets/verification.json) includes the checks over 120 seconds. Floating-point roundoff may vary slightly across platforms.

The editorial layout reserves white space on the illustrated cover and limits the unused body height at the end of interior pages to 5%.

[Return to Lecture 16](../) · [Course index](../../)
