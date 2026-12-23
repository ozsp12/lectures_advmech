# Uma partícula em um anel preso a molas

Uma partícula de massa $m$ desliza sem atrito sobre um anel circular vertical de massa $M$, cuja translação é restrita à direção horizontal por uma guia. Duas molas idênticas, relaxadas em $X=0$, ligam o anel a suportes fixos. As coordenadas independentes são o deslocamento horizontal $X$ do centro e o ângulo $\theta$ da partícula, medido a partir da vertical descendente. A nota deduz a lagrangiana, as equações de Euler–Lagrange não lineares e os modos normais, discute a transferência de momento por meio da força de contato e compara dois experimentos de soltura. A energia das duas molas é $kX^2$, de modo que a rigidez efetiva é $2k$.

Para $M=2.4\,\mathrm{kg}$, $m=0.9\,\mathrm{kg}$, $a=0.95\,\mathrm{m}$ e $k=14\,\mathrm{N/m}$, as frequências acopladas são aproximadamente $2.468$ e $4.447\,\mathrm{rad/s}$. Quando a partícula parte do repouso em $\theta_0=60^\circ$, a reação de contato acelera inicialmente o anel para a direita. A simulação HTML permite girar a câmera, modificar as condições iniciais e acompanhar o deslocamento, o ângulo e a energia. A integração independente verifica as acelerações, a ordem dos modos e a conservação de energia em 120 s.

## Materiais

- [Nota de aula em português (PDF)](lecture_01_ring.pdf) e [fonte LaTeX](lecture_01_ring.tex).
- [Apresentação Beamer em português (PDF)](Ring_Beamer.pdf) e [fonte LaTeX](Ring_Beamer.tex). São 15 slides estáticos, com equações numeradas e deduções intermediárias.
- [Bibliografia BibTeX](references.bib).
- [Simulação HTML](aula_01_anel_com_molas.html) · [abrir no GitHub Pages](https://ozsp12.github.io/lectures_advmech/lecture_16_lagrange/spring_mounted_ring/aula_01_anel_com_molas.html).
- Vídeos: [soltura](ring_release.mp4), [modo lento](ring_slow.mp4) e [modo rápido](ring_fast.mp4). Exibir durante os slides 9 e 13. Os vídeos existentes foram preservados, com seus rótulos originais.
- [Verificação Python](verify.py) e [recursos gráficos e evidências](assets/), incluindo [relatório JSON](assets/verification.json), trajetórias CSV dos primeiros 12 s e [verificação complementar](assets/verify_beamer.py) com [resultados](assets/beamer_verification.txt).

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
python assets/verify_beamer.py
```

Os scripts `assets/render_video.cjs` (vídeos originais) e `assets/render_posters.cjs` (fotogramas em português), executados dentro de `assets/` com Node.js e `@napi-rs/canvas`, utilizam o mesmo `video_engine.js`. A simulação HTML pública permanece independente.

[Voltar à aula 16](../) · [Índice do curso](../../)
