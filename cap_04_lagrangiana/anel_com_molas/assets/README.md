# Recursos e proveniência

| Recurso | Conteúdo e origem |
|---|---|
| [ring.pdf](ring.pdf) | Esquema do anel, centro móvel e molas; geometria do modelo da nota. |
| [ring_vectors.pdf](ring_vectors.pdf) | Vetores radial, tangencial e decomposição da velocidade; relações cinemáticas da nota. |
| [ring_modes.pdf](ring_modes.pdf) | Deslocamentos dos dois modos normais; `../gerar_graficos.py`, solução analítica da linearização. |
| [ring_runs.pdf](ring_runs.pdf) | Trajetórias de soltura; `../gerar_graficos.py`, CSVs dos dois experimentos. |
| [ring_error.pdf](ring_error.pdf) | Discrepância angular normalizada para 6° e 60°; `../gerar_graficos.py` e modelo `../verify.py`. |
| [bead_displaced_12s.csv](bead_displaced_12s.csv) · [ring_displaced_12s.csv](ring_displaced_12s.csv) | Estados RK4 e erro de energia em unidades SI a 60 Hz. Gerados por `../verify.py`. |
| [verification.json](verification.json) | Frequências, acelerações, ângulos, erros de energia e de linearização calculados pelo mesmo script. |
| [verificar_estabilidade.py](verificar_estabilidade.py) · [verificacao_complementar.txt](verificacao_complementar.txt) | Verificação independente via SciPy e relatório textual dos resultados da apresentação. |
| [video_engine.js](video_engine.js) | Equações de movimento, integrador RK4, parâmetros, projeção e rotinas de desenho. |
| [render_video.cjs](render_video.cjs) | Gera quadros JPEG dos três vídeos; utiliza estados calculados pelo Python para soltura e modos. |
| [render_posters.cjs](render_posters.cjs) | Gera fotogramas estáticos com rótulos em português para as apresentações históricas. |
| [ring_release_poster.jpg](ring_release_poster.jpg) · [slow_mode_poster.jpg](slow_mode_poster.jpg) · [fast_mode_poster.jpg](fast_mode_poster.jpg) | Fotogramas inseridos nas apresentações históricas. |
| [anel_com_molas.html](anel_com_molas.html) | Simulador autônomo; comparado com o modelo de referência por `../verificar_html.py`. |
| [verificacao_html.json](verificacao_html.json) | Relatório de concordância dos dois presets HTML com os CSVs Python. |
| [video_states.json](video_states.json) | Estados dos quadros a 30 Hz, calculados pelo módulo Python, com a pausa registrada. |
| [ring_release.mp4](ring_release.mp4) · [ring_slow.mp4](ring_slow.mp4) · [ring_fast.mp4](ring_fast.mp4) | MP4 gerados pelo pipeline Python, renderizador Node e FFmpeg. |
| [video_provenance.json](video_provenance.json) | Parâmetros, versões, hashes SHA-256 e dimensões dos MP4 efetivamente regenerados por `../gerar_videos.py`. |
| [proveniencia.json](proveniencia.json) | Inventário de arquivos, hashes Git anteriores e hashes SHA-256 dos arquivos disponíveis na execução de reorganização. |

Os CSVs e o relatório numérico foram reproduzidos com igualdade de bytes em relação ao estado anterior. As três figuras quantitativas foram regeneradas por `../gerar_graficos.py` a partir do modelo e dos CSVs; os dois esquemas geométricos históricos foram mantidos, pois os seus geradores originais não constavam do repositório. Os fotogramas estáticos legados foram preservados. A simulação HTML é independente, mas concorda com os dois experimentos Python dentro da tolerância registrada. Os vídeos utilizam estados Python e o motor de desenho JavaScript.

[Voltar à aula](../)
