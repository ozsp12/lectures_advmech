# Recursos e proveniência

| Recurso | Conteúdo e origem |
|---|---|
| [helicoid_cover.pdf](helicoid_cover.pdf) · [gerar_capa.py](gerar_capa.py) | Helicoide em malha vetorial monocromática para a capa; gerado por parametrização matemática, sem dados externos. |
| [helix.pdf](helix.pdf) · [gerar_helicoide.py](gerar_helicoide.py) | Hélice e helicoide com raio, passo e velocidade tangente, mais projeção transversal. |
| [helix_field.pdf](helix_field.pdf) | Cortes do campo transversal em três alturas, conforme o gradiente do potencial. |
| [helix_exchange.pdf](helix_exchange.pdf) | Variações dos momentos angular e axial na órbita perturbada; `../gerar_graficos.py` e CSV perturbado. |
| [helix_runs.pdf](helix_runs.pdf) | Raio e desvio axial das duas trajetórias; `../gerar_graficos.py` e CSVs. |
| [helix_projection.pdf](helix_projection.pdf) | Projeção transversal e retrato radial `(ρ, dρ/dt)`; `../gerar_graficos.py` e CSVs. |
| [exact_12s.csv](exact_12s.csv) · [perturbed_12s.csv](perturbed_12s.csv) | Estados cartesianos e erros dos invariantes, em unidades SI a 60 Hz; gerados por `../verify.py`. |
| [verification.json](verification.json) | Erros de energia e momento helicoidal e raios das órbitas calculados pelo mesmo script. |
| [verificar_estabilidade.py](verificar_estabilidade.py) · [verificacao_complementar.txt](verificacao_complementar.txt) | Verificação independente com SciPy da solução exata, estabilidade linear e orientação da projeção. |
| [video_engine.js](video_engine.js) | Campo de forças, integrador RK4, parâmetros e projeção tridimensional. |
| [render_video.cjs](render_video.cjs) | Renderiza as duas trajetórias calculadas em Python em quadros JPEG a 30 fps, pausando por dois segundos em t = 6 s. |
| [render_posters.cjs](render_posters.cjs) · [helix_at_6s.jpg](helix_at_6s.jpg) | Script e fotograma em português utilizado na apresentação histórica. |
| [potencial_helicoidal.html](potencial_helicoidal.html) | Simulador autônomo; comparado com o modelo de referência por `../verificar_html.py`. |
| [verificacao_html.json](verificacao_html.json) | Relatório de concordância dos dois presets HTML com os CSVs Python. |
| [video_states.json](video_states.json) | Estados dos quadros a 30 Hz, calculados pelo módulo Python, com a pausa registrada. |
| [helix_simulation.mp4](helix_simulation.mp4) | MP4 gerado pelo pipeline Python, renderizador Node e FFmpeg. |
| [video_provenance.json](video_provenance.json) | Parâmetros, versões, hashes SHA-256 e dimensões do MP4 efetivamente regenerado por `../gerar_videos.py`. |
| [proveniencia.json](proveniencia.json) | Inventário de arquivos, hashes Git anteriores e hashes SHA-256 dos arquivos disponíveis na execução de reorganização. |

Os CSVs e o relatório numérico foram reproduzidos com igualdade de bytes em relação ao estado anterior. A capa, a Figura 1 e as três figuras quantitativas têm fontes próprias. O diagrama histórico dos cortes do campo foi preservado porque seu gerador original não constava do repositório. O fotograma estático legado foi preservado. A simulação HTML é independente, mas concorda com os dois experimentos Python dentro da tolerância registrada. O vídeo utiliza estados Python e o motor de desenho JavaScript.

[Voltar à aula](../)
