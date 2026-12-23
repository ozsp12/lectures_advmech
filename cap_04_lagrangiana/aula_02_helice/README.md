# Movimento em um potencial helicoidal

## Assuntos

- Potencial helicoidal e coordenadas cilíndricas
- Equações de Euler–Lagrange
- Simetria helicoidal, Noether e coordenadas cíclicas
- Órbitas exatas e perturbadas

## Materiais

- [Nota de aula em português (PDF)](lecture_02_helix.pdf) e [fonte LaTeX](lecture_02_helix.tex).
- [Apresentação Beamer em português (PDF)](Helix_Beamer.pdf) e [fonte LaTeX](Helix_Beamer.tex). São 13 slides estáticos com equações numeradas, incluindo a dedução de Noether, a rota curta para o Exame Unificado de Pós-Graduações em Física (EUF) e uma questão de múltipla escolha.
- [Bibliografia BibTeX](references.bib).
- [Simulação HTML](aula_02_potencial_helicoidal.html) · [abrir no GitHub Pages](https://ozsp12.github.io/lectures_advmech/cap_04_lagrangiana/aula_02_helice/aula_02_potencial_helicoidal.html).
- [Vídeo da simulação](helix_simulation.mp4), para exibição no slide 11. O vídeo existente foi preservado, com seus rótulos originais.
- [Verificação Python](verify.py) e [recursos gráficos e evidências](recursos/), incluindo [relatório JSON](recursos/verification.json), trajetórias CSV dos primeiros 12 s e [verificação complementar de estabilidade linear](recursos/verify_beamer.py) com [resultados](recursos/beamer_verification.txt).

## Reprodução

Compile a nota a partir desta pasta:

```sh
pdflatex lecture_02_helix.tex
bibtex lecture_02_helix
pdflatex lecture_02_helix.tex
pdflatex lecture_02_helix.tex
```

Compile a apresentação:

```sh
pdflatex Helix_Beamer.tex
pdflatex Helix_Beamer.tex
```

Para a verificação numérica:

```sh
python -m pip install numpy
python verify.py
python recursos/verify_beamer.py
```

Os scripts `recursos/render_video.cjs` (vídeo original) e `recursos/render_posters.cjs` (fotogramas em português), executados dentro de `recursos/` com Node.js e `@napi-rs/canvas`, utilizam o mesmo `video_engine.js`. A simulação HTML pública permanece independente.

[Voltar ao capítulo 4](../) · [Índice do curso](../../)
