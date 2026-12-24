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
| `python modelo.py graficos` | Gera as figuras quantitativas a partir do modelo e dos CSVs, além da capa e da figura do helicoide. |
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
pdflatex potencial_helicoidal.tex
bibtex potencial_helicoidal
pdflatex potencial_helicoidal.tex
pdflatex potencial_helicoidal.tex
```

[Voltar ao capítulo](../) · [Diretrizes](../../DIRETRIZES.md) · [Índice do curso](../../)
