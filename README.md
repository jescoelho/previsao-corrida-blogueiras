# Prevendo eliminações na Corrida das Blogueiras com transcrições e machine learning

> **Papel:** vitrine do projeto e mapa do repositório (primeiro arquivo a ler).  
> **Escopo:** cobre pergunta, dados, como rodar, estrutura, regras de escopo, limitações e licença; não cobre decisões (ficam em `docs/decisoes.md`) nem o estado das tarefas (fica em `docs/01_entendimento_do_negocio.md`, seção "Estado do projeto").  
> **Tarefa do guia:** 6.3 (relatório final), versão resumida.  
> **Atualizado em:** 13/12/2026 · **Atualize quando:** mudar um resultado, a estrutura ou o jeito de rodar.


> **Pergunta de pesquisa:** é possível prever quem será eliminada em cada episódio usando apenas o que é falado nele?

A [Corrida das Blogueiras](https://www.youtube.com/@DivaDepressao) é um reality show do canal Diva Depressão. A cada episódio, as participantes disputam uma prova, as piores vão para o **Flop** e uma delas é eliminada pelos jurados. Este projeto tenta prever essa eliminação, episódio a episódio, ao longo de 8 temporadas.

## Objetivo

**Geral:** prever, a cada episódio, qual participante será eliminada, usando como dado de entrada apenas a transcrição dos vídeos. A wiki de fãs é usada só como gabarito.

**Específicos:**
1. Construir a base de transcrições e o gabarito de eliminações das temporadas 1 a 8.
2. Extrair variáveis da fala por participante e episódio: desempenho anunciado (quem venceu, quem foi para o Flop, quem se salvou), menções e o histórico delas.
3. Treinar um modelo de aprendizado de máquina com essas variáveis.
4. Avaliar o acerto em temporadas não usadas no treino e, por fim, em episódios ainda não exibidos.

## O que já existe e o que é novo

Prever resultados de reality shows com dados não é novo. *RuPaul's Drag Race*, com formato muito parecido (as duas piores disputam um *lip sync*), tem modelos desde 2013 e já teve uma [competição aberta de previsão](https://dataforprogress.org/rpdr/2019/2/14/announcing-the-data-for-progress-rupauls-drag-race-machine-learning-competition). No *Survivor*, já houve [modelos a partir dos confessionários](https://mspries.github.io/Team_Survivor.html). No Brasil, estudos sobre o BBB usam o [Twitter/X](https://doi.org/10.1590/1808-5245.31.142154), não a fala do programa.

O que este projeto acrescenta:
- uma modelagem da Corrida das Blogueiras: não encontrei outra publicada (uma busca na web em 13/12/2026, sem varredura sistemática);
- o uso da **fala do próprio programa**, em português, numa eliminação decidida por júri;
- uma previsão feita só a partir da fala, sem dados estruturados de desempenho como entrada.

## Dados

| Arquivo | Conteúdo | No repositório? |
|---|---|---|
| `data/raw/cdb_transcricoes_raw.json` | Legendas dos 68 vídeos da competição (T1–T8): feitas por pessoas nas T3 e T4, automáticas nas demais | **Não**: conteúdo do canal, não redistribuído |
| `data/raw/cdb_progresso_wiki.json` | Tabela de progresso por episódio da [Wiki Corrida das Blogueiras](https://corridadasblogueiras.fandom.com/pt-br/) | Sim (CC BY-SA) |
| `data/processed/eliminacoes.csv` | Gabarito: quem saiu em qual episódio, conferido com as legendas | Sim |
| `data/processed/progresso_wiki_longo.csv` | Resultado de cada participante em cada episódio | Sim |
| `data/processed/indice_episodios.csv` | Catálogo dos vídeos (temporada, ordem, link) | Sim |
| `data/processed/base_treino.csv` | Base de modelagem: participante × episódio. A versão atual usa o histórico da wiki e será refeita na fase 3 com variáveis da fala | Sim |

As transcrições ficam só na máquina local, fora do controle de versão (veja o `.gitignore`). O repositório publica apenas variáveis derivadas delas e trechos curtos usados como evidência. Como cada arquivo bruto foi coletado está em [`references/coleta.md`](references/coleta.md); todas as tabelas de `data/processed/` são geradas por código.

## Como rodar

Na raiz do projeto:

```bash
pip install -r requirements.txt
python -m previsao_cdb.preparar_tabelas   # índice de episódios, progresso da wiki e gabarito
python -m previsao_cdb.montar_base        # base de modelagem: data/processed/base_treino.csv
```

Depois, os notebooks em `notebooks/`, na ordem das fases.

## Estrutura do repositório

Segue o modelo Cookiecutter Data Science adaptado ao CRISP-DM; as regras estão na [decisão sobre estrutura e escopo](docs/decisoes.md#d28).

| Caminho | O que contém | Quando atualizar |
|---|---|---|
| `README.md` | Vitrine do projeto: pergunta, objetivo, dados, como rodar e esta estrutura | quando mudar um resultado, a estrutura ou o jeito de rodar |
| `data/raw/` | Dados brutos, nunca editados. As legendas completas não vão para o GitHub (veja `.gitignore`) | ao refazer a coleta |
| `data/interim/` | Tabelas intermediárias geradas pelos notebooks (descrição dos dados, contagens, amostras), nomeadas `<nº da tarefa>_<assunto>.csv` | ao rodar o notebook de novo |
| `data/processed/` | Tabelas finais geradas só por código (`python -m previsao_cdb.preparar_tabelas` e `previsao_cdb.montar_base`), CSVs com ";" e UTF-8 com BOM | sempre por código, nunca à mão |
| `previsao_cdb/` | Código reutilizável; os notebooks só o chamam (detalhe abaixo) | quando mudar a lógica |
| `notebooks/` | Um notebook por fase que exige código, com texto, código e saídas salvas | ao concluir ou revisar uma tarefa da fase |
| `docs/01_entendimento_do_negocio.md` | Produtos da fase 1: objetivos, situação, metas de mineração de dados e plano | quando uma decisão mudar o escopo ou o critério |
| `docs/decisoes.md` | Registro de cada decisão (data, opções, motivo). Fonte da verdade das decisões; o quadro do plano só as resume | a cada decisão nova |
| `docs/tarefas/` | Uma especificação curta por tarefa do quadro. Documentação de trabalho, publicada junto. Modelo em `_modelo.md` | ao criar, concluir ou mudar uma tarefa |
| `references/` | `coleta.md` (origem e método de coleta, tarefa 2.1) e `referencias.md` (fontes consultadas) | quando mudar a coleta ou surgir fonte nova |
| `coleta/` | Código usado no navegador para extrair as legendas do YouTube (JavaScript) | só se a coleta mudar |

Código em `previsao_cdb/`:

| Arquivo | O que faz |
|---|---|
| `dados.py` | Catálogo de episódios, caminhos e lista dos episódios cuja saída é dita no próprio vídeo |
| `wiki.py`, `preparar_tabelas.py` | Leem a tabela da wiki e geram o índice de episódios, o progresso e o gabarito |
| `montar_base.py` | Monta a base de modelagem (participante × episódio) |
| `legendas.py`, `nomes.py` | Leitura das legendas e dicionário de nomes (apelidos e grafias) |
| `descricao.py` | Descrição dos dados brutos: legendas por episódio e valores das células da wiki |
| `avaliacao.py` | Critério de aprovação: escore de Brier contra o palpite aleatório, teste de permutação e simulação de poder |

Ainda não existem `reports/` (entregáveis da fase 6) nem `models/` (só se houver modelo salvo): são criadas quando houver o primeiro arquivo.

**Regras de escopo** (a decisão e os motivos estão em [`docs/decisoes.md`](docs/decisoes.md#d28)):
1. Todo arquivo é produto de uma tarefa do guia do CRISP-DM, código usado por um notebook, dado, ou apoio listado na tabela acima. Se não cabe, não entra.
2. Dado bruto não se edita. Toda tabela de `data/interim/` e `data/processed/` nasce de código e se refaz rodando de novo.
3. Lógica que se repete vai para `previsao_cdb/`; o notebook explica e chama.
4. Tabela intermediária se chama `<nº da tarefa>_<assunto>.csv`.
5. Pasta nova só com decisão registrada; pasta vazia não existe.
6. Mudou a estrutura: atualizar esta tabela e a decisão no mesmo dia.

Fora do repositório ficam o quadro "Plano do projeto" (status das tarefas e próximo passo) e o guia do CRISP-DM (`claude/crisp-dm-guia.md`, documento do projeto no Claude), com as tarefas e os produtos oficiais de cada fase.

**Onde fica o produto de cada tarefa:** fase 1 em `docs/01_entendimento_do_negocio.md`; fase 2 no notebook 02 (mais `references/coleta.md` para a tarefa 2.1); fases 3 a 6 em um notebook por fase, com a lógica em `previsao_cdb/` e as decisões em `docs/decisoes.md`. O campo "Saídas" da especificação de cada tarefa (`docs/tarefas/`) diz onde o produto fica.

Notebooks por fase:

| Arquivo | Fase | Conteúdo |
|---|---|---|
| [`docs/01_entendimento_do_negocio.md`](docs/01_entendimento_do_negocio.md) | 1. Entendimento do negócio | objetivo, escopo, avaliação, premissas e riscos, plano |
| [`notebooks/02_entendimento_dos_dados.ipynb`](notebooks/02_entendimento_dos_dados.ipynb) | 2. Entendimento dos dados | descrição dos dados (tarefa 2.2), exploração da fala sobre o Flop (2.3) e qualidade: gabarito e legendas (2.4) |

Cada escolha metodológica, com as alternativas consideradas e o motivo, está em [`docs/decisoes.md`](docs/decisoes.md).

## Metodologia (resumo)

- **Unidade de análise:** uma participante em um episódio. Alvo: foi eliminada naquele episódio?
- **Entrada:** só a transcrição. A wiki de fãs é o gabarito de quem saiu.
- **Sem vazamento:** a previsão do episódio N usa a transcrição completa dele e dos anteriores, nunca a do episódio seguinte, em que a eliminação é anunciada. Episódios em que a saída é dita no próprio vídeo ficam fora da avaliação.
- **Etapas:** desenvolvimento nas temporadas 1 a 7 (treina em seis, testa na que ficou de fora, uma de cada vez); homologação na temporada 8 (eps. 1 a 6), usada uma única vez com o modelo fechado; depois, previsão de episódios ainda não exibidos.
- **Métrica e critério de aprovação:** escore de Brier (o erro das probabilidades que o modelo dá às candidatas à eliminação; menor é melhor), comparado ao palpite aleatório por teste de permutação com p < 0,05 nas temporadas 1 a 7 (D21), só em episódios com eliminação.
- **Referência:** o acerto esperado de um palpite aleatório entre as participantes do Flop que não foram anunciadas como vencedoras ou salvas ao fim do episódio, isto é, o que qualquer espectador sabe ao terminar de assistir.

## Limitações

- Base pequena: cerca de 60 episódios e 55 eliminações. Os números variam bastante de uma temporada para outra.
- O gabarito vem de uma wiki de fãs. Os casos duvidosos foram conferidos nas legendas e confirmaram a wiki (notebook 02, verificação da qualidade: conferência do gabarito).
- Formatos especiais (repescagem, maratona, semifinais sem Flop) estão no mesmo modelo dos episódios comuns.
- A T8 estava em exibição na coleta: entram os episódios 1 a 6, reservados para a homologação (só 3 deles são avaliáveis: o ep. 2 teve desistência e nenhuma eliminação, o ep. 5 não teve eliminação e a saída do ep. 6 é dita no próprio vídeo).
- As legendas automáticas escrevem os nomes pelo som e não indicam quem fala (notebook 02, verificação da qualidade: qualidade das legendas).

## Próximos passos

- [x] Conferir se a fala permite identificar quem foi para o Flop e quem se salvou: sim, nos 17 episódios da amostra (notebook 02).
- [ ] Unificar os nomes das participantes nas legendas (dicionário de nomes).
- [ ] Extrair as variáveis da fala e refazer a base de modelagem.
- [ ] Treinar o modelo e compará-lo com a referência.

## Licença

- **Código:** [MIT](LICENSE).
- **Dados derivados da wiki** (`data/raw/cdb_progresso_wiki.json` e tabelas geradas a partir dele): [CC BY-SA](https://creativecommons.org/licenses/by-sa/3.0/), conforme a licença da Wiki Corrida das Blogueiras.
- **Episódios e legendas:** pertencem ao canal Diva Depressão / DiaTV e não são redistribuídos aqui. O projeto publica só contagens, variáveis derivadas e resultados. A coleta das legendas está descrita em [`references/coleta.md`](references/coleta.md); os termos do YouTube restringem o acesso automatizado e o uso do conteúdo sem permissão, e esse risco está registrado em [`docs/decisoes.md`](docs/decisoes.md) (decisão sobre o direito de uso das legendas).

## Fontes

- Episódios: canal Diva Depressão (YouTube).
- Gabarito: [Wiki Corrida das Blogueiras](https://corridadasblogueiras.fandom.com/pt-br/) (Fandom), licença CC BY-SA.
