# Prevendo eliminações na Corrida das Blogueiras com transcrições e machine learning

> **Só pelo que se falou até ali, qual é a chance de cada uma sair? E esse palpite é melhor do que dividir por igual?**

A [Corrida das Blogueiras](https://www.youtube.com/@DivaDepressao) é um reality show do canal Diva Depressão. A cada episódio, as participantes disputam uma prova, as piores vão para o **Flop** e uma delas é eliminada. Este projeto tenta dar a chance de cada candidata sair, usando só o que foi falado no episódio e nos anteriores.

A história completa começa em [Entendimento do negócio](docs/01_entendimento_do_negocio.md).

## O que já existe e o que é novo

Prever resultados de reality shows com dados não é novo. *RuPaul's Drag Race*, com formato muito parecido (as duas piores disputam um *lip sync*), tem modelos desde 2013 e já teve uma [competição aberta de previsão](https://dataforprogress.org/rpdr/2019/2/14/announcing-the-data-for-progress-rupauls-drag-race-machine-learning-competition). No *Survivor*, já houve [modelos a partir dos confessionários](https://mspries.github.io/Team_Survivor.html). No Brasil, estudos sobre o BBB usam o [Twitter/X](https://doi.org/10.1590/1808-5245.31.142154), não a fala do programa.

O que este projeto acrescenta:
- uma modelagem da Corrida das Blogueiras: não encontrei outra publicada (uma busca na web em 13/12/2026, sem varredura sistemática);
- o uso da **fala do próprio programa**, em português, numa eliminação decidida por júri;
- um palpite feito só a partir da fala, sem tabelas de desempenho como entrada.

## Dados

| Arquivo | Conteúdo | No repositório? |
|---|---|---|
| `data/raw/cdb_transcricoes_raw.json` | Legendas dos 68 vídeos da competição (T1–T8): feitas por pessoas nas T3 e T4, automáticas nas demais | **Não**: conteúdo do canal, não redistribuído |
| `data/raw/cdb_progresso_wiki.json` | Tabela de progresso por episódio da [Wiki Corrida das Blogueiras](https://corridadasblogueiras.fandom.com/pt-br/) | Sim (CC BY-SA) |
| `data/processed/eliminacoes.csv` | Gabarito: quem saiu em qual episódio, conferido nas legendas nos casos duvidosos | Sim |
| `data/processed/progresso_wiki_longo.csv` | Resultado de cada participante em cada episódio | Sim |
| `data/processed/indice_episodios.csv` | Catálogo dos vídeos (temporada, ordem, link) | Sim |
| `data/processed/base_treino.csv` | Base de modelagem: participante × episódio. A versão atual usa o histórico da wiki, que o palpite não pode usar; será refeita na preparação dos dados | Sim |

As transcrições ficam só na máquina local, fora do controle de versão (veja o `.gitignore`). O repositório publica apenas variáveis derivadas delas e trechos curtos usados como evidência. Como cada arquivo bruto foi coletado está em [`references/coleta.md`](references/coleta.md); todas as tabelas de `data/processed/` são geradas por código.

## Como rodar

Na raiz do projeto:

```bash
pip install -r requirements.txt
python -m previsao_cdb.preparar_tabelas   # índice de episódios, progresso da wiki e gabarito
python -m previsao_cdb.montar_base        # tabela antiga, com o histórico da wiki; será refeita
```

Depois, os notebooks em `notebooks/`, na ordem do nome.

## Estrutura do repositório

Segue o modelo Cookiecutter Data Science adaptado ao CRISP-DM; as regras estão na [decisão sobre estrutura e escopo](docs/decisoes.md#d28).

| Caminho | O que contém | Quando atualizar |
|---|---|---|
| `README.md` | Vitrine do projeto: pergunta, objetivo, dados, como rodar e esta estrutura | quando mudar um resultado, a estrutura ou o jeito de rodar |
| `data/raw/` | Dados brutos, nunca editados. As legendas completas não vão para o GitHub (veja `.gitignore`) | ao refazer a coleta |
| `data/interim/` | Tabelas intermediárias geradas pelos notebooks (descrição dos dados, contagens, amostras), nomeadas `<tarefa>_<assunto>.csv`, como `descricao_legendas.csv` | ao rodar o notebook de novo |
| `data/processed/` | Tabelas finais geradas só por código (`python -m previsao_cdb.preparar_tabelas` e `previsao_cdb.montar_base`), CSVs com ";" e UTF-8 com BOM | sempre por código, nunca à mão |
| `previsao_cdb/` | Código reutilizável; os notebooks só o chamam (detalhe abaixo) | quando mudar a lógica |
| `notebooks/` | Um notebook por tarefa que exige código, com texto, código e saídas salvas. O nome começa pelo número da fase e uma letra: `02a_descricao`, `02b_qualidade`, `02c_exploracao` | ao concluir ou revisar uma tarefa da fase |
| `docs/01_…` a `docs/06_…` | Um texto por fase: o que ela responde e entrega. A fase 1 traz também o plano | ao começar ou fechar uma fase |
| `docs/decisoes.md` | Registro de cada decisão (data, opções, motivo) | a cada decisão nova |
| `references/` | `coleta.md` (origem e método de coleta) e `referencias.md` (fontes consultadas) | quando mudar a coleta ou surgir fonte nova |
| `coleta/` | Código usado no navegador para coletar as legendas do YouTube e as tabelas da wiki (JavaScript) | só se a coleta mudar |

Código em `previsao_cdb/`:

| Arquivo | O que faz |
|---|---|
| `dados.py` | Catálogo de episódios, caminhos e lista dos episódios cuja saída é dita no próprio vídeo |
| `wiki.py`, `preparar_tabelas.py` | Leem a tabela da wiki e geram o índice de episódios, o progresso e o gabarito |
| `montar_base.py` | Monta a base de modelagem (participante × episódio) |
| `legendas.py`, `nomes.py` | Leitura das legendas e dicionário de nomes (apelidos e grafias) |
| `descricao.py` | Descrição dos dados: tamanho das legendas, quais episódios recebem nota e contagem provisória de candidatas |
| `avaliacao.py` | Regra de aprovação: nota de erro (escore de Brier), teste de sorte e simulação. Ainda não exige erro menor que o do palpite por igual |

Ainda não existem `reports/` (entregáveis da fase 6) nem `models/` (só se houver modelo salvo): são criadas quando houver o primeiro arquivo.

**Regras de escopo** (a decisão e os motivos estão em [`docs/decisoes.md`](docs/decisoes.md#d28)):
1. Todo arquivo é produto de uma tarefa do guia do CRISP-DM, código usado por um notebook, dado, ou apoio listado na tabela acima. Se não cabe, não entra.
2. Dado bruto não se edita. Toda tabela de `data/interim/` e `data/processed/` nasce de código e se refaz rodando de novo.
3. Lógica que se repete vai para `previsao_cdb/`; o notebook explica e chama.
4. Tabela intermediária se chama `<tarefa>_<assunto>.csv`.
5. Pasta nova só com decisão registrada; pasta vazia não existe.
6. Mudou a estrutura: atualizar esta tabela e a decisão no mesmo dia.

Fora do repositório ficam o quadro do projeto (andamento das tarefas) e o resumo do guia do CRISP-DM.

| Fase | Texto | Código |
|---|---|---|
| Entendimento do negócio | [01](docs/01_entendimento_do_negocio.md) | — |
| Entendimento dos dados | [02](docs/02_entendimento_dos_dados.md) | [descrição](notebooks/02a_descricao.ipynb) |
| Preparação dos dados | [03](docs/03_preparacao_dos_dados.md) | ainda não há |
| Modelagem | [04](docs/04_modelagem.md) | ainda não há |
| Avaliação | [05](docs/05_avaliacao.md) | ainda não há |
| Implantação | [06](docs/06_implantacao.md) | ainda não há |

## Limitações

- Base pequena: 43 episódios com nota nas temporadas 1 a 7. Os números variam bastante de uma temporada para outra.
- O gabarito vem de uma wiki de fãs. Os casos duvidosos foram conferidos nas legendas e confirmaram a wiki (coluna `observacao` de `data/processed/eliminacoes.csv`).
- Formatos especiais (repescagem, maratona, semifinais sem Flop) estão no mesmo modelo dos episódios comuns.
- A T8 estava em exibição na coleta: entram os episódios 1 a 6, reservados para a homologação (só 3 deles são avaliáveis: o ep. 2 teve desistência e nenhuma eliminação, o ep. 5 não teve eliminação e a saída do ep. 6 é dita no próprio vídeo).
- As legendas automáticas escrevem os nomes pelo som e não indicam quem fala.

## Licença

- **Código:** [MIT](LICENSE).
- **Dados derivados da wiki** (`data/raw/cdb_progresso_wiki.json` e tabelas geradas a partir dele): [CC BY-SA](https://creativecommons.org/licenses/by-sa/3.0/), conforme a licença da Wiki Corrida das Blogueiras.
- **Episódios e legendas:** pertencem ao canal Diva Depressão / DiaTV e não são redistribuídos aqui. O projeto publica só contagens, variáveis derivadas, resultados e trechos curtos usados como evidência. A coleta das legendas está descrita em [`references/coleta.md`](references/coleta.md); os termos do YouTube restringem o acesso automatizado e o uso do conteúdo sem permissão, e esse risco está registrado em [`docs/decisoes.md`](docs/decisoes.md) (decisão sobre o direito de uso das legendas).

## Fontes

- Episódios: canal Diva Depressão (YouTube).
- Gabarito: [Wiki Corrida das Blogueiras](https://corridadasblogueiras.fandom.com/pt-br/) (Fandom), licença CC BY-SA.
