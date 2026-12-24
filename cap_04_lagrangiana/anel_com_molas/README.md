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
| [Módulo Python](modelo.py) | Modelo físico, integração RK4, verificações independentes, geração de CSVs, figuras e vídeos e validação do simulador HTML. |
| [Recursos](assets/) | Figuras, dados, simulação, vídeo(s), relatórios e proveniência. |


## Reprodução

A partir da pasta da aula, instale as dependências Python, Node.js e FFmpeg
(incluindo FFprobe):

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8
npm install --prefix assets @napi-rs/canvas@0.1.100
python modelo.py
```

O comando executa todas as etapas e salva os recursos em `assets/`. Também é
possível executar apenas uma etapa:

| Comando | Função |
|---|---|
| `python modelo.py verificar` | Integração RK4 por 120 s, passo de 1/480 s; exporta 12 s a 60 Hz e verifica os invariantes. |
| `python modelo.py estabilidade` | Verificação complementar independente e relatório textual. |
| `python modelo.py graficos` | Gera as figuras quantitativas a partir do modelo e dos CSVs. |
| `python modelo.py html` | Compara os dois presets HTML com os estados Python, tolerância absoluta de 10⁻⁷. |
| `python modelo.py videos` | Calcula estados em Python a 30 Hz, renderiza quadros em Node.js e codifica MP4 em FFmpeg. |

As etapas de gráficos e HTML utilizam os CSVs gerados pela etapa `verificar`.
O comando de vídeos também admite `--output-dir CAMINHO`. Os relatórios
[verificacao_html.json](assets/verificacao_html.json),
[video_provenance.json](assets/video_provenance.json) e
[proveniencia.json](assets/proveniencia.json) registram os testes, os parâmetros,
as versões de software e os hashes dos recursos publicados. Consulte a
[tabela de recursos](assets/) para o detalhamento dos arquivos.

Compile a nota após a geração dos recursos:

```sh
pdflatex anel_com_molas.tex
bibtex anel_com_molas
pdflatex anel_com_molas.tex
pdflatex anel_com_molas.tex
```

[Voltar ao capítulo](../) · [Diretrizes](../../DIRETRIZES.md) · [Índice do curso](../../)
