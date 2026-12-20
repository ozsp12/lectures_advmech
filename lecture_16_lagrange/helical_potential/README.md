# Motion in a Helical Potential

A particle moves in three dimensions under the potential $U=U_0\rho\cos(\varphi-2\pi z/b)$. The lecture develops the Cartesian force field, the cylindrical-coordinate Lagrangian, the Euler–Lagrange equations and the screw symmetry combining a rotation with an axial translation. It derives the associated Noether charge, identifies a cyclic coordinate and contrasts an exact helical orbit with an orbit launched with a perturbed transverse speed. The numerical discussion distinguishes conservation laws from the geometrical appearance of a trajectory.

For $m=1\,\mathrm{kg}$, $U_0=0.6\,\mathrm{N}$, $R=0.6\,\mathrm{m}$ and $b=7.5\,\mathrm{m}$, the positive-frequency exact helix satisfies $\Omega=1\,\mathrm{rad/s}$ and $v=\Omega b/(2\pi)$. The independent Cartesian integration checks the analytical trajectory and the conservation of energy and screw momentum in both runs; the absolute sampled errors in the two invariants remain below $10^{-13}$ in their respective SI units over 120 seconds.

The simulation displays the trajectory in a rotatable three-dimensional perspective, with a cylindrical reference grid and synchronized transverse projection. Drag to orbit, scroll to zoom, and use Reset view to restore the camera. The cyan trajectory shows the exact solution, the amber path shows the integrated motion; the Trail and Force controls toggle their respective overlays. The grid is a visual guide, not a physical boundary, and axial distances are displayed at one quarter of the transverse scale for clarity. The simulation permits changing the initial condition between the exact helix and the perturbed orbit. At six seconds the perturbed radius is approximately $0.433\,\mathrm{m}$ and its axial coordinate is $7.458\,\mathrm{m}$.

## Materials

- [Lecture notes (PDF)](lecture_02_helix.pdf)
- [LaTeX source](lecture_02_helix.tex), [shared style](lecture_style.tex), [author page](about_author.tex), [TikZ cover](cover_art.tex)
- [BibTeX bibliography](references.bib) and [compiled bibliography](lecture_02_helix.bbl)
- [Interactive HTML simulation](aula_02_potencial_helicoidal.html) — download and open locally in a browser with JavaScript enabled.
- [Figures](figures/) — vector illustrations used by the manuscript.
- [Verification script](verify.py) and [numerical evidence](assets/) (JSON report, terminal output and sampled trajectories over the first 12 seconds).

## Reproducibility

From this directory, compile the lecture with a standard TeX Live or MiKTeX installation:

```sh
pdflatex lecture_02_helix.tex
bibtex lecture_02_helix
pdflatex lecture_02_helix.tex
pdflatex lecture_02_helix.tex
```

The included bibliography file also permits compilation without regenerating BibTeX. To reproduce the numerical evidence, install NumPy and run:

```sh
python -m pip install numpy
python verify.py
```

The verification uses independent Python implementations of classical fourth-order Runge–Kutta integration with a time step of 1/480 s. The CSV files sample the first 12 seconds at 60 Hz; the JSON and text reports include the checks over 120 seconds. Floating-point roundoff may vary slightly across platforms.

The editorial layout reserves white space on the illustrated cover and limits the unused body height at the end of interior pages to 5%.

[Return to Lecture 16](../) · [Course index](../../)
