# Potencial helicoidal

## Assuntos

Potencial helicoidal e coordenadas cilíndricas. Equações de Euler–Lagrange. Simetria helicoidal, teorema de Noether e coordenadas cíclicas. Órbitas exatas e perturbadas. Estabilidade linear.

## Resumo

Considera-se uma partícula livre de vínculos em um potencial estático cuja direção de força transversal gira com a coordenada axial. A aula deduz as equações de movimento, identifica a simetria combinada de rotação e translação e obtém a grandeza conservada associada pelo teorema de Noether. Determina-se a condição para uma órbita helicoidal de raio constante e examina-se a dinâmica de pequenas perturbações. O helicoide constitui uma referência geométrica, não um trilho físico. A integração numérica independente verifica a energia e o momento helicoidal.

## Materiais

| Material | Descrição |
|---|---|
| [Nota de aula (PDF)](potencial_helicoidal.pdf) · [LaTeX](potencial_helicoidal.tex) | Dedução analítica, helicoide, campo de forças, simetria, órbitas e experimentos numéricos. |
| [Referências BibTeX](references.bib) | Referências bibliográficas utilizadas na nota. |
| [Simulação HTML](assets/potencial_helicoidal.html) · [Abrir no GitHub Pages](https://ozsp12.github.io/lectures_advmech/cap_04_lagrangiana/potencial_helicoidal/assets/potencial_helicoidal.html) | Simulador tridimensional interativo, com órbitas exata e perturbada e parâmetros ajustáveis. |
| [Vídeo da simulação](assets/helix_simulation.mp4) | Comparação simultânea das duas órbitas; 12 s de evolução física e 2 s de pausa em t = 6 s. |
| [Verificação numérica](verify.py) | Integração RK4 em coordenadas cartesianas; verifica a solução exata, a conservação da energia e do momento helicoidal. |
| [Gerador de vídeos](gerar_videos.py) | Calcula estados em Python, renderiza quadros em Node.js e codifica o MP4 silencioso com FFmpeg, registrando versões e hashes. |
| [Gerador de gráficos](gerar_graficos.py) | Reconstitui as três figuras quantitativas a partir dos dados e equações do modelo Python. |
| [Verificação do HTML](verificar_html.py) | Compara a integração dos dois presets do simulador com os CSVs Python a 60 Hz por 12 s. |
| [Recursos](assets/) | Figuras vetoriais, scripts de geração da capa e da Figura 1, CSVs, verificações e proveniência. |

## Reprodução

Na pasta da aula, compile a nota:

```sh
pdflatex potencial_helicoidal.tex
bibtex potencial_helicoidal
pdflatex potencial_helicoidal.tex
pdflatex potencial_helicoidal.tex
```

Reproduza as trajetórias, as verificações e as ilustrações do helicoide:

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8
python verify.py
python assets/verificar_estabilidade.py
python gerar_graficos.py
python assets/gerar_capa.py
python assets/gerar_helicoide.py
```

O primeiro script integra a dinâmica por 120 s com passo de 1/480 s, exporta 12 s a 60 Hz e verifica os invariantes. A verificação complementar usa SciPy para confirmar a solução cartesiana, analisar a estabilidade linear e conferir a orientação da projeção. Os dois scripts de figuras produzem diretamente os PDFs vetoriais empregados na capa e na introdução.

Para gerar o vídeo, instale Node.js e FFmpeg (incluindo FFprobe). Execute:

```sh
npm install --prefix assets @napi-rs/canvas@0.1.100
python gerar_videos.py
```

O gerador calcula estados da dinâmica em Python e cria quadros em um diretório temporário, codifica o MP4 a 30 fps e grava os estados em `video_states.json` e a proveniência em `video_provenance.json` em `videos_reproduzidos/`. Use `--output-dir CAMINHO` para mudar o destino. O vídeo publicado foi gerado por esse módulo, que não utiliza a integração JavaScript para determinar as posições. O [registro de reprodução](assets/video_provenance.json) contém parâmetros físicos, versões do software, hashes SHA-256 e contagem de quadros. A [tabela de recursos](assets/) descreve a cadeia de dados.

Valide também os dois presets do simulador HTML com Node.js:

```sh
python verificar_html.py
```

O relatório [verificacao_html.json](assets/verificacao_html.json) registra os erros máximos por componente de estado e o teste com tolerância absoluta de 10⁻⁷.

[Voltar ao capítulo](../) · [Diretrizes](../../DIRETRIZES.md) · [Índice do curso](../../)
