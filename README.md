# Prevendo eliminações na Corrida das Blogueiras com transcrições e machine learning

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
- a primeira modelagem da Corrida das Blogueiras;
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

As transcrições ficam só na máquina local, fora do controle de versão (veja o `.gitignore`). O repositório publica apenas variáveis derivadas delas e trechos curtos usados como evidência. Como cada arquivo bruto foi coletado está em [`docs/coleta.md`](docs/coleta.md); todas as tabelas de `data/processed/` são geradas por código.

## Como rodar

Na raiz do projeto:

```bash
pip install -r requirements.txt
python -m src.preparar_tabelas   # índice de episódios, progresso da wiki e gabarito
python -m src.montar_base        # base de modelagem: data/processed/base_treino.csv
```

Depois, os notebooks em `notebooks/`, na ordem das fases.

## Estrutura do repositório

```
coleta/      código usado no navegador para coletar as legendas
data/        raw/ (brutos) e processed/ (gerados por código)
docs/        coleta.md (origem dos dados) e decisoes.md (registro de decisões)
notebooks/   um notebook por fase do CRISP-DM, com texto, código e resultados
reports/     tabelas e figuras de resultado
src/         funções reutilizáveis e scripts que geram as tabelas
```

| Notebook | Fase | Conteúdo |
|---|---|---|
| [`02_entendimento_dos_dados.ipynb`](notebooks/02_entendimento_dos_dados.ipynb) | 2. Entendimento dos dados | inventário, conferência do gabarito, qualidade das legendas |

Cada escolha metodológica, com as alternativas consideradas e o motivo, está em [`docs/decisoes.md`](docs/decisoes.md).

## Metodologia (resumo)

- **Unidade de análise:** uma participante em um episódio. Alvo: foi eliminada naquele episódio?
- **Entrada:** só a transcrição. A wiki de fãs é o gabarito de quem saiu.
- **Sem vazamento:** a previsão do episódio N usa a transcrição completa dele e dos anteriores, nunca a do episódio seguinte, em que a eliminação é anunciada. Episódios em que a saída é dita no próprio vídeo ficam fora da avaliação.
- **Etapas:** desenvolvimento nas temporadas 1 a 7 (treina em seis, testa na que ficou de fora, uma de cada vez); homologação na temporada 8 (eps. 1 a 6), usada uma única vez com o modelo fechado; depois, previsão de episódios ainda não exibidos.
- **Métricas:** top-1 (a participante mais provável foi a eliminada) e top-2 (a eliminada estava entre as 2 mais prováveis), só em episódios com eliminação.
- **Referência:** o acerto esperado de um palpite aleatório entre as participantes do Flop que não foram anunciadas como vencedoras ou salvas ao fim do episódio, isto é, o que qualquer espectador sabe ao terminar de assistir.

## Limitações

- Base pequena: cerca de 60 episódios e 55 eliminações. Os números variam bastante de uma temporada para outra.
- O gabarito vem de uma wiki de fãs. Os casos duvidosos foram conferidos nas legendas e confirmaram a wiki (notebook 02, seção 2.2).
- Formatos especiais (repescagem, maratona, semifinais sem Flop) estão no mesmo modelo dos episódios comuns.
- A T8 estava em exibição na coleta: entram os episódios 1 a 6.
- As legendas automáticas escrevem os nomes pelo som e não indicam quem fala (notebook 02, seção 2.3).

## Próximos passos

- [ ] Conferir se a fala permite identificar quem foi para o Flop e quem se salvou.
- [ ] Unificar os nomes das participantes nas legendas (dicionário de nomes).
- [ ] Extrair as variáveis da fala e refazer a base de modelagem.
- [ ] Treinar o modelo e compará-lo com a referência.

## Licença

- **Código:** [MIT](LICENSE).
- **Dados derivados da wiki** (`data/raw/cdb_progresso_wiki.json` e tabelas geradas a partir dele): [CC BY-SA](https://creativecommons.org/licenses/by-sa/3.0/), conforme a licença da Wiki Corrida das Blogueiras.
- **Episódios e legendas:** pertencem ao canal Diva Depressão / DiaTV e não são redistribuídos aqui.

## Fontes

- Episódios: canal Diva Depressão (YouTube).
- Gabarito: [Wiki Corrida das Blogueiras](https://corridadasblogueiras.fandom.com/pt-br/) (Fandom), licença CC BY-SA.
