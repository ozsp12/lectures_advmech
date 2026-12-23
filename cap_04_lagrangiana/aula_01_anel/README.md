# Uma partícula em um anel preso a molas

## Assuntos

- Vínculos móveis e coordenadas generalizadas
- Equações acopladas de Euler–Lagrange
- Conservação de energia, forças de contato e modos normais

## Materiais

- [Nota de aula em português (PDF)](lecture_01_ring.pdf) e [fonte LaTeX](lecture_01_ring.tex).
- [Apresentação Beamer em português (PDF)](Ring_Beamer.pdf) e [fonte LaTeX](Ring_Beamer.tex). São 15 slides estáticos, com equações numeradas e deduções intermediárias.
- [Bibliografia BibTeX](references.bib).
- [Simulação HTML](aula_01_anel_com_molas.html) · [abrir no GitHub Pages](https://ozsp12.github.io/lectures_advmech/cap_04_lagrangiana/aula_01_anel/aula_01_anel_com_molas.html).
- Vídeos: [soltura](ring_release.mp4), [modo lento](ring_slow.mp4) e [modo rápido](ring_fast.mp4). Exibir durante os slides 9 e 13. Os vídeos existentes foram preservados, com seus rótulos originais.
- [Verificação Python](verify.py) e [recursos gráficos e evidências](recursos/), incluindo [relatório JSON](recursos/verification.json), trajetórias CSV dos primeiros 12 s e [verificação complementar](recursos/verify_beamer.py) com [resultados](recursos/beamer_verification.txt).

## Reprodução

Compile a nota a partir desta pasta:

```sh
pdflatex lecture_01_ring.tex
bibtex lecture_01_ring
pdflatex lecture_01_ring.tex
pdflatex lecture_01_ring.tex
```

Compile a apresentação:

```sh
pdflatex Ring_Beamer.tex
pdflatex Ring_Beamer.tex
```

Para a verificação numérica:

```sh
python -m pip install numpy
python verify.py
python recursos/verify_beamer.py
```

Os scripts `recursos/render_video.cjs` (vídeos originais) e `recursos/render_posters.cjs` (fotogramas em português), executados dentro de `recursos/` com Node.js e `@napi-rs/canvas`, utilizam o mesmo `video_engine.js`. A simulação HTML pública permanece independente.

[Voltar ao capítulo 4](../) · [Índice do curso](../../)
