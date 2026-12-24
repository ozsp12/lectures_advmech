# Anel com molas

## Assuntos

Vínculos móveis e coordenadas generalizadas. Equações acopladas de Euler–Lagrange. Conservação de energia, forças de contato e modos normais.

## Resumo

Uma partícula move-se sobre um anel vertical de massa finita, cujo centro se desloca horizontalmente sob a ação de duas molas. A aula deduz as equações não lineares acopladas para o deslocamento do anel e o ângulo da partícula, determina as acelerações e forças de contato e estuda a aproximação de pequenas oscilações. Os modos normais, com frequências de aproximadamente 2,468 e 4,447 rad/s para os parâmetros adotados, são comparados às trajetórias numéricas. A conservação da energia é verificada por integração independente.

## Materiais

| Material | Descrição |
|---|---|
| [Nota de aula (PDF)](anel_com_molas.pdf) · [LaTeX](anel_com_molas.tex) | Dedução das equações, análise de forças, modos normais e experimentos numéricos. |
| [Referências BibTeX](references.bib) | Referências bibliográficas utilizadas na nota. |
| [Simulação HTML](assets/anel_com_molas.html) · [Abrir no GitHub Pages](https://ozsp12.github.io/lectures_advmech/cap_04_lagrangiana/anel_com_molas/assets/anel_com_molas.html) | Simulador interativo com parâmetros físicos ajustáveis e visualização tridimensional. |
| [Soltura](assets/ring_release.mp4) | Vídeo de 14 s: 12 s de evolução não linear e 2 s de pausa no primeiro ponto de retorno.  |
| [Modo lento](assets/ring_slow.mp4) · [Modo rápido](assets/ring_fast.mp4) | Vídeos de 8 s da solução linear de cada modo normal. |
| [Verificação numérica](verify.py) | Integração Runge–Kutta de quarta ordem das equações acopladas; calcula frequências, acelerações iniciais, erros de energia e discrepância da aproximação linear. |
| [Gerador de vídeos](gerar_videos.py) | Calcula os estados em Python, renderiza quadros em Node.js e codifica os MP4 silenciosos com FFmpeg, registrando as versões e os hashes. |
| [Gerador de gráficos](gerar_graficos.py) | Reconstitui as três figuras quantitativas a partir dos dados e equações do modelo Python. |
| [Verificação do HTML](verificar_html.py) | Compara a integração dos dois presets do simulador com os CSVs Python a 60 Hz por 12 s. |
| [Recursos](assets/) | Figuras, dados numéricos, scripts de renderização, verificações independentes e proveniência dos artefatos. |

## Reprodução

Na pasta da aula, compile a nota:

```sh
pdflatex anel_com_molas.tex
bibtex anel_com_molas
pdflatex anel_com_molas.tex
pdflatex anel_com_molas.tex
```

Reproduza as trajetórias e as verificações:

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8
python verify.py
python assets/verificar_estabilidade.py
python gerar_graficos.py
```

O primeiro script integra por 120 s, com passo de 1/480 s, salva os primeiros 12 s em CSV a 60 Hz e testa a conservação da energia. O segundo emprega uma integração independente com SciPy para conferir frequências, forças, primeiro ponto de retorno e outras grandezas da solução.

Para gerar os vídeos, instale Node.js e FFmpeg (incluindo FFprobe). Execute:

```sh
npm install --prefix assets @napi-rs/canvas@0.1.100
python gerar_videos.py
```

O gerador calcula estados da dinâmica em Python e cria os quadros em um diretório temporário, codifica os três MP4 a 30 fps e grava os estados em `video_states.json` e a proveniência em `video_provenance.json` em `videos_reproduzidos/`. Para alterar o destino, use `--output-dir CAMINHO`. Os vídeos publicados foram gerados por esse módulo, que não utiliza a integração JavaScript para determinar as posições. O [registro de reprodução](assets/video_provenance.json) descreve os parâmetros físicos, as versões do software, os hashes SHA-256 e as contagens de quadros. A [tabela de recursos](assets/) descreve o restante da cadeia de dados.

Valide também os dois presets do simulador HTML com Node.js:

```sh
python verificar_html.py
```

O relatório [verificacao_html.json](assets/verificacao_html.json) registra os erros máximos por componente de estado e o teste com tolerância absoluta de 10⁻⁷.

[Voltar ao capítulo](../) · [Diretrizes](../../DIRETRIZES.md) · [Índice do curso](../../)
