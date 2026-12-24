# Anel com molas

Uma partícula desliza sem atrito em um anel ligado a duas molas. São deduzidas as equações de Euler–Lagrange e analisados os modos normais e a conservação de energia.

## Arquivos e proveniência

| Arquivo | Conteúdo | Origem |
|---|---|---|
| [assets/aula_01_anel_com_molas.html](assets/aula_01_anel_com_molas.html) | Simulação interativa | HTML/JavaScript autônomo legado, não alimentado pelo módulo Python. |
| [assets/bead_displaced_12s.csv](assets/bead_displaced_12s.csv) | Trajetória com deslocamento inicial da partícula (12 s) | verify.py; integração RK4. |
| [assets/verificacao_complementar.txt](assets/verificacao_complementar.txt) | Resultado da verificação complementar | verificar_estabilidade.py. |
| [assets/fast_mode_poster.jpg](assets/fast_mode_poster.jpg) | Fotograma do modo rápido | render_posters.cjs; modelo JavaScript. |
| [assets/render_posters.cjs](assets/render_posters.cjs) | Renderizador de fotogramas legado | Node.js, @napi-rs/canvas e video_engine.js. |
| [assets/render_video.cjs](assets/render_video.cjs) | Renderizador de quadros de vídeo legado | Node.js, @napi-rs/canvas e video_engine.js. |
| [assets/ring_displaced_12s.csv](assets/ring_displaced_12s.csv) | Trajetória com deslocamento inicial do anel (12 s) | verify.py; integração RK4. |
| [assets/ring_error.pdf](assets/ring_error.pdf) | Erro da aproximação linear | Figura legada; erro verificado por verify.py, gerador da figura não localizado. |
| [assets/ring_fast.mp4](assets/ring_fast.mp4) | Vídeo do modo rápido | Legado: quadros de render_video.cjs e modelo JavaScript; não gerado em Python. |
| [assets/ring_modes.pdf](assets/ring_modes.pdf) | Modos normais | Figura legada; frequências verificadas por verify.py; renderizador específico não localizado. |
| [assets/ring_release_poster.jpg](assets/ring_release_poster.jpg) | Fotograma da soltura | render_posters.cjs; modelo JavaScript. |
| [assets/ring_release.mp4](assets/ring_release.mp4) | Vídeo da soltura | Legado: quadros de render_video.cjs e modelo JavaScript; etapa de codificação não documentada no módulo Python. |
| [assets/ring_runs.pdf](assets/ring_runs.pdf) | Trajetórias não lineares | Figura legada; trajetórias independentes em CSV, gerador da figura não localizado. |
| [assets/ring_slow.mp4](assets/ring_slow.mp4) | Vídeo do modo lento | Legado: quadros de render_video.cjs e modelo JavaScript; não gerado em Python. |
| [assets/ring_vectors.pdf](assets/ring_vectors.pdf) | Vetores e velocidades | Figura legada; gerador específico não localizado. |
| [assets/ring.pdf](assets/ring.pdf) | Geometria do sistema | Figura legada; gerador específico não localizado. |
| [assets/slow_mode_poster.jpg](assets/slow_mode_poster.jpg) | Fotograma do modo lento | render_posters.cjs; modelo JavaScript. |
| [assets/verification.json](assets/verification.json) | Relatório de validação numérica | verify.py; invariantes e testes analíticos. |
| [assets/verificar_estabilidade.py](assets/verificar_estabilidade.py) | Verificação complementar independente | Script Python legado; mantido como evidência científica. |
| [assets/video_engine.js](assets/video_engine.js) | Modelo e motor de visualização legado | JavaScript, independente da integração Python. |
| [lecture_01_ring.pdf](lecture_01_ring.pdf) | Nota de aula | Compilação LaTeX existente. |
| [lecture_01_ring.tex](lecture_01_ring.tex) | Fonte da nota | LaTeX; teoria, bibliografia e figuras de assets. |
| [references.bib](references.bib) | Referências da nota | Referências bibliográficas utilizadas. |
| [verify.py](verify.py) | Modelo de referência e verificação numérica | Python, NumPy; RK4, passo 1/480 s; dados amostrados a 60 Hz. |

## Reprodução

Na pasta da aula, execute `python -m pip install numpy scipy` e `python verify.py` para reproduzir os CSVs e o relatório; a conferência complementar é executada com `python assets/verificar_estabilidade.py`. Para compilar a nota, execute `pdflatex lecture_01_ring.tex`, `bibtex lecture_01_ring` e duas novas chamadas a `pdflatex`.

Os vídeos e as simulações existentes são materiais legados gerados por JavaScript; devem migrar para o pipeline Python antes de serem considerados reproduzíveis segundo a nova diretriz. A origem das figuras PDF legadas também ainda deve ser consolidada. O relatório existente documenta os testes numéricos previamente realizados; esses artefatos não foram regenerados nesta reorganização.

[Capítulo](../) · [Diretrizes](../../DIRETRIZES.md)
