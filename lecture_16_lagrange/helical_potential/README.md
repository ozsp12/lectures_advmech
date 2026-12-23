# Movimento em um potencial helicoidal

Uma partícula move-se em três dimensões, sem vínculos, sob o potencial $U=U_0\rho\cos(\varphi-2\pi z/b)$. A nota deduz o campo de forças em coordenadas cartesianas, a lagrangiana em coordenadas cilíndricas e as equações de Euler–Lagrange. A simetria helicoidal combina uma rotação com uma translação axial, preservando a fase $\psi=\varphi-\kappa z$, onde $\kappa=2\pi/b$. O teorema de Noether fornece a grandeza conservada $\Lambda=p_\varphi+p_z/\kappa$, que também pode ser obtida pela introdução de uma coordenada cíclica. A conservação de energia e de $\Lambda$ não exige uma trajetória de raio constante.

Para $m=1\,\mathrm{kg}$, $U_0=0.6\,\mathrm{N}$, $R=0.6\,\mathrm{m}$ e $b=7.5\,\mathrm{m}$, a hélice exata satisfaz $\Omega=1\,\mathrm{rad/s}$ e $v=\Omega b/(2\pi)$. A integração cartesiana independente compara a órbita exata com uma órbita perturbada e verifica a conservação das duas grandezas em 120 s. A simulação HTML permite girar a câmera, modificar os parâmetros e observar a projeção transversal, a trajetória e os gráficos temporais. Sua curva ciano é uma guia geométrica de fase constante (raio de 1 m), não um vínculo físico; no vídeo e na figura do Beamer a guia é traçada em $R=0.6\,\mathrm{m}$.

## Materiais

- [Nota de aula em português (PDF)](lecture_02_helix.pdf) e [fonte LaTeX](lecture_02_helix.tex).
- [Apresentação Beamer em português (PDF)](Helix_Beamer.pdf) e [fonte LaTeX](Helix_Beamer.tex). São 13 slides estáticos com equações numeradas, incluindo a dedução de Noether, a rota curta para o Exame Unificado de Pós-Graduações em Física (EUF) e uma questão de múltipla escolha.
- [Bibliografia BibTeX](references.bib).
- [Simulação HTML](aula_02_potencial_helicoidal.html) · [abrir no GitHub Pages](https://ozsp12.github.io/lectures_advmech/lecture_16_lagrange/helical_potential/aula_02_potencial_helicoidal.html).
- [Vídeo da simulação](helix_simulation.mp4), para exibição no slide 11. O vídeo existente foi preservado, com seus rótulos originais.
- [Verificação Python](verify.py) e [recursos gráficos e evidências](assets/), incluindo [relatório JSON](assets/verification.json), trajetórias CSV dos primeiros 12 s e [verificação complementar de estabilidade linear](assets/verify_beamer.py) com [resultados](assets/beamer_verification.txt).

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
python assets/verify_beamer.py
```

Os scripts `assets/render_video.cjs` (vídeo original) e `assets/render_posters.cjs` (fotogramas em português), executados dentro de `assets/` com Node.js e `@napi-rs/canvas`, utilizam o mesmo `video_engine.js`. A simulação HTML pública permanece independente.

[Voltar à aula 16](../) · [Índice do curso](../../)
