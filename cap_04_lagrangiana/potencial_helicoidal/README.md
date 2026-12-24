# Potencial helicoidal

Estudo do movimento sob um potencial helicoidal, em coordenadas cilíndricas e cartesianas, com simetria contínua, integral de Noether e comparação de órbitas.

## Arquivos e proveniência

| Arquivo | Conteúdo | Origem |
|---|---|---|
| [assets/aula_02_potencial_helicoidal.html](assets/aula_02_potencial_helicoidal.html) | Simulação interativa | HTML/JavaScript autônomo legado, não alimentado pelo módulo Python. |
| [assets/verificacao_complementar.txt](assets/verificacao_complementar.txt) | Resultado da verificação complementar | verificar_estabilidade.py. |
| [assets/exact_12s.csv](assets/exact_12s.csv) | Trajetória helicoidal exata (12 s) | verify.py; integração RK4. |
| [assets/helix_at_6s.jpg](assets/helix_at_6s.jpg) | Fotograma das órbitas em 6 s | render_posters.cjs; modelo JavaScript. |
| [assets/helix_exchange.pdf](assets/helix_exchange.pdf) | Troca de momentos | Figura legada; invariantes verificados por verify.py, gerador da figura não localizado. |
| [assets/helix_field.pdf](assets/helix_field.pdf) | Cortes do campo de forças | Figura legada; gerador específico não localizado. |
| [assets/helix_projection.pdf](assets/helix_projection.pdf) | Projeção transversal e espaço de fase radial | Figura legada; gerador específico não localizado. |
| [assets/helix_runs.pdf](assets/helix_runs.pdf) | Comparação das órbitas | Figura legada; trajetórias independentes em CSV, gerador da figura não localizado. |
| [assets/helix_simulation.mp4](assets/helix_simulation.mp4) | Vídeo comparativo das órbitas | Legado: quadros de render_video.cjs e modelo JavaScript; não gerado em Python. |
| [assets/helix.pdf](assets/helix.pdf) | Geometria helicoidal | Figura legada; gerador específico não localizado. |
| [assets/perturbed_12s.csv](assets/perturbed_12s.csv) | Trajetória perturbada (12 s) | verify.py; integração RK4. |
| [assets/render_posters.cjs](assets/render_posters.cjs) | Renderizador de fotogramas legado | Node.js, @napi-rs/canvas e video_engine.js. |
| [assets/render_video.cjs](assets/render_video.cjs) | Renderizador de quadros de vídeo legado | Node.js, @napi-rs/canvas e video_engine.js. |
| [assets/verification.json](assets/verification.json) | Relatório de validação numérica | verify.py; invariantes e testes analíticos. |
| [assets/verificar_estabilidade.py](assets/verificar_estabilidade.py) | Verificação complementar independente | Script Python legado; mantido como evidência científica. |
| [assets/video_engine.js](assets/video_engine.js) | Modelo e motor de visualização legado | JavaScript, independente da integração Python. |
| [lecture_02_helix.pdf](lecture_02_helix.pdf) | Nota de aula | Compilação LaTeX existente. |
| [lecture_02_helix.tex](lecture_02_helix.tex) | Fonte da nota | LaTeX; teoria, bibliografia e figuras de assets. |
| [references.bib](references.bib) | Referências da nota | Referências bibliográficas utilizadas. |
| [verify.py](verify.py) | Modelo de referência e verificação numérica | Python, NumPy; RK4, passo 1/480 s; dados amostrados a 60 Hz. |

## Reprodução

Na pasta da aula, execute `python -m pip install numpy scipy` e `python verify.py` para reproduzir os CSVs e o relatório; a conferência complementar é executada com `python assets/verificar_estabilidade.py`. Para compilar a nota, execute `pdflatex lecture_02_helix.tex`, `bibtex lecture_02_helix` e duas novas chamadas a `pdflatex`.

Os vídeos e as simulações existentes são materiais legados gerados por JavaScript; devem migrar para o pipeline Python antes de serem considerados reproduzíveis segundo a nova diretriz. A origem das figuras PDF legadas também ainda deve ser consolidada. O relatório existente documenta os testes numéricos previamente realizados; esses artefatos não foram regenerados nesta reorganização.

[Capítulo](../) · [Diretrizes](../../DIRETRIZES.md)
