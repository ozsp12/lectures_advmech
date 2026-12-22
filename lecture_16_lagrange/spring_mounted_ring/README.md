# A Bead on a Spring-Mounted Ring

A bead of mass $m$ slides without friction along a vertical circular ring of mass $M$, mounted horizontally between two springs. The independent coordinates are the displacement $X$ of the ring and the bead's angle $\theta$ from the downward vertical. The lecture derives the kinetic coupling, the nonlinear Euler–Lagrange equations and the normal modes close to equilibrium, and compares two release experiments. It explains how momentum can be exchanged through the moving constraint even in the absence of an instantaneous spring force. Numerical investigations contrast the full dynamics with the small-angle solution and quantify conservation of energy over 120 seconds.

For the parameters used in the note ($M=2.4\,\mathrm{kg}$, $m=0.9\,\mathrm{kg}$, $a=0.95\,\mathrm{m}$ and $k=14\,\mathrm{N/m}$ per spring), the two natural frequencies are approximately $2.468$ and $4.447\,\mathrm{rad/s}$. The bead released at $60^\circ$ initially drives the ring to the right. The companion simulation reproduces the two release conditions, and the verification script independently solves the coupled mass-matrix equations.

The interactive HTML uses a rotatable 3D representation of the translating ring, the two fixed spring mounts and the bead, with physical motion confined to the vertical plane. The bead-displaced and ring-displaced presets match the two lecture experiments; a small-angle and a rotating-bead preset permit further exploration. The time-series panels track the ring displacement and bead angle, and the energy indicator monitors absolute drift. Drag the canvas or use its arrow keys to rotate the camera; Step 1 s advances one second of physical time. All code is embedded in the HTML and runs offline.

The included test checks the mode ordering, initial acceleration, energy conservation, and the maximum angular discrepancy between the nonlinear and linearized solutions. The largest sampled energy drift over 120 seconds is approximately $1.21\times10^{-9}\,\mathrm{J}$.

## Materials

- [Lecture notes (PDF)](lecture_01_ring.pdf)
- [Complete LaTeX source](lecture_01_ring.tex) — includes the preamble, TikZ cover, author page and lecture text
- [BibTeX bibliography](references.bib)
- [Interactive HTML simulation](aula_01_anel_com_molas.html) — download and open locally in a browser with JavaScript enabled.
- [Verification script](verify.py) and [assets](assets/) — vector illustrations, JSON report, terminal output and sampled trajectories over the first 12 seconds.

## Beamer presentation for the video lecture

Version 3 contains 23 logical frames (72 PDF pages with progressive overlays), in British English. It develops the coupled Euler–Lagrange equations, predicts the initial motion, explains the contact forces and horizontal momentum balance, compares the coupled and uncoupled frequencies and illustrates both normal modes. The PDF uses full-screen stills at the simulation frames; play the separate silent Full HD videos during recording. The source archive includes the frame-by-frame revision notes and independent numerical verification.

- [Beamer slides, version 3 (PDF)](Ring_Beamer_v3.pdf)
- [Beamer source (TeX)](Ring_Beamer_v3.tex) and [complete source archive (ZIP)](Ring_Beamer_v3_sources.zip) — extract the archive and run `pdflatex Ring_Beamer_v3.tex` twice. All required figures and verification scripts are included.
- [Nonlinear release experiment (MP4)](ring_release_v3.mp4), [slow normal mode (MP4)](ring_slow_v3.mp4), and [fast normal mode (MP4)](ring_fast_v3.mp4) — 1920 × 1080, 30 fps, suitable for OBS and video editing.

[Version 2](Ring_Beamer_v2.pdf) and the [original presentation](Ring_Beamer.pdf) remain available for reference.

## Reproducibility

From this directory, compile the lecture with a standard TeX Live or MiKTeX installation:

```sh
pdflatex lecture_01_ring.tex
bibtex lecture_01_ring
pdflatex lecture_01_ring.tex
pdflatex lecture_01_ring.tex
```

To reproduce the numerical evidence, install NumPy and run:

```sh
python -m pip install numpy
python verify.py
```

The verification uses independent Python implementations of classical fourth-order Runge–Kutta integration with a time step of 1/480 s. The CSV files sample the first 12 seconds at 60 Hz; the JSON and text reports include the checks over 120 seconds. Floating-point roundoff may vary slightly across platforms.

The editorial layout reserves white space on the illustrated cover and limits the unused body height at the end of interior pages to 5%.

[Return to Lecture 16](../) · [Course index](../../)
