# Diretrizes de produção — Mecânica Avançada

## Proposta editorial

O repositório é um livro vivo de aulas de mecânica avançada. Mantêm-se os dez capítulos numerados, com nomes curtos em português, sem acentos ou caracteres especiais nos caminhos. O desenvolvimento é livre: os capítulos não são uma sequência fixa de aulas. A ementa é redigida em texto corrido, sem enumeração de tópicos, e pode evoluir com o projeto.

Cada capítulo contém um README breve, com a ementa e uma tabela das aulas efetivamente disponíveis, contendo o nome (link) e uma descrição do conteúdo. Não se numeram as aulas nem se utilizam prefixos `aula_01`, versões ou datas em seus diretórios. Exemplos: `anel_com_molas`, `potencial_helicoidal`, `efeito_dzhanibekov`.

## Estrutura de uma aula

```text
cap_04_lagrangiana/
├── README.md
└── potencial_helicoidal/
    ├── README.md
    ├── potencial_helicoidal.tex
    ├── potencial_helicoidal.pdf
    ├── referencias.bib
    ├── modelo.py
    └── assets/
        ├── trajetorias.csv
        ├── verificacao.json
        ├── trajetorias.png
        ├── simulacao.html
        └── movimento.mp4
```

A árvore é ilustrativa, não obrigatória quanto aos nomes dos arquivos específicos. O núcleo da aula consiste nas notas em PDF e LaTeX e nos recursos científicos reproduzíveis. A bibliografia local é mantida quando necessária, sem duplicação desnecessária. Todos os recursos — figuras, tabelas de dados, vídeos MP4, simulações HTML, relatórios de verificação e imagens ilustrativas — ficam em `assets/`. O código Python que os gera deve permanecer acessível. Não se produzem apresentações Beamer. Imagens generativas são opcionais, com finalidade ilustrativa; apresentações PowerPoint somente quando fizerem sentido ou forem solicitadas.

## Proveniência dos dados e dos recursos

O módulo Python constitui a fonte de verdade dos resultados: explicitar equações, algoritmo, parâmetros, unidades, condições iniciais, tolerâncias e sementes quando aplicáveis. Gerar os dados, gráficos, tabelas e vídeos diretamente a partir desse modelo. Um pipeline Python pode usar FFmpeg para codificar MP4. Simulações HTML devem consumir os dados gerados pelo Python ou demonstrar concordância com o modelo de referência por testes. Registrar o comando de reprodução, dependências e suas versões relevantes, e os insumos de cada artefato. Manter os dados necessários à reprodução; excluir intermediários volumosos dispensáveis.

As figuras científicas devem refletir os resultados do modelo. Imagens generativas não quantitativas devem ser identificadas como ilustrações, com origem e descrição do método, sem servir como evidência numérica. Um recurso legado cuja produção não possa ser reproduzida deve ser identificado explicitamente como tal, sem inventar proveniência.

## README de cada aula

Escrever uma síntese breve e uma tabela com cada arquivo, inclusive cada asset: nome/link, finalidade e proveniência (código gerador e insumos; indicar origem não confirmada quando necessário). Acrescentar comandos suficientes para reproduzir a aula e os recursos, dependências e resultado das verificações realizadas. É possível agrupar arquivos homogêneos na mesma linha desde que todos os nomes estejam identificados. O README deve ser legível, objetivo e sem resultados redundantes.

## Notas e publicação

A nota deve ser científica e didática, em português, seguindo o padrão editorial já estabelecido de capa, identificação do autor, afiliação, contato e ORCID, equações numeradas e referenciadas, figuras legíveis e referências bibliográficas. Preservar o nível de rigor necessário, mas adequar a extensão ao problema. Validar o modelo e os invariantes físicos pertinentes, executar a geração, inspecionar o PDF e os vídeos, conferir o inventário e links relativos e atualizar o README do capítulo. Publicar no GitHub apenas quando solicitado, evitando duplicatas e respeitando o trabalho simultâneo.

A diretriz também orienta a skill **Mecânica Avançada**, destinada a aplicar esse fluxo em novas aulas.
