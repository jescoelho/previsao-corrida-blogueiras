# Fase 1 — Entendimento do negócio

> **Papel:** produtos da fase 1 e estado do projeto (última seção).  
> **Escopo:** uma seção por tarefa do guia (1.1 a 1.4) e o estado do projeto; não cobre o histórico de decisões nem o código.  
> **Tarefa do guia:** 1.1, 1.2, 1.3 e 1.4.  
> **Atualizado em:** 13/12/2026 · **Atualize quando:** uma decisão mudar o escopo ou o critério; ao fechar qualquer tarefa (tabela de estado).

Primeira fase do CRISP-DM: o que o projeto quer responder, com que dados, dentro de que limites e como o resultado será avaliado. Este documento diz o que vale; o motivo de cada escolha está no [registro de decisões](decisoes.md).

## 1.1 Objetivos do negócio

### Contexto

A **Corrida das Blogueiras** é um reality show do canal Diva Depressão, no YouTube, com 8 temporadas. Em cada episódio, as participantes disputam uma prova. As piores vão para o **Flop**, onde disputam uma nova prova, e uma delas é eliminada pelos jurados. Ao fim do episódio, costuma-se anunciar quem venceu ou se salvou do Flop; quem saiu é revelado no começo do episódio seguinte.

**Situação do projeto.** Projeto pessoal de portfólio em ciência de dados, publicado no GitHub, feito e decidido por uma pessoa só. Não há organização cliente nem patrocinador (o guia do CRISP-DM pede organização, pessoas-chave e patrocinadores; aqui, adaptado). Os resultados são para quem avaliar o portfólio.

**Problema.** Não se sabe se o que é dito nos episódios antecipa quem será eliminada. Essa é a pergunta de pesquisa do README.

**Solução atual e suas falhas.** Até onde o README registra, não há modelagem anterior da Corrida das Blogueiras. Em outros reality shows há modelos para o *RuPaul's Drag Race* e modelos a partir dos confessionários do *Survivor*, e os estudos brasileiros sobre o BBB usam o Twitter/X. Nenhum usa a fala do próprio programa, em português, numa eliminação decidida por júri.

### Objetivos

**Objetivo principal.** Prever, a cada episódio, qual participante será eliminada, usando como dado de entrada **apenas a transcrição dos vídeos** ([decisão sobre o objetivo](decisoes.md#d13)).

**Perguntas relacionadas** (formuladas a partir dos objetivos específicos do README):
1. A fala de um episódio permite estimar a chance de cada candidata ao Flop ser eliminada melhor do que um palpite aleatório entre elas?
2. Quais informações da fala (desempenho anunciado, menções e o histórico delas) carregam esse sinal?
3. O resultado se mantém em temporadas não usadas no treino e em episódios ainda não exibidos?

O objetivo foi redefinidodurante a fase 2: a versão inicial comparava a fala com o histórico de desempenho da wiki ([decisão sobre o objetivo inicial](decisoes.md#d1) e [decisão sobre o critério inicial](decisoes.md#d2)). A mudança e o motivo estão registrados em `decisoes.md`, na seção "Revisão do objetivo".

### Critérios de sucesso do negócio

**Metas realistas.** A base tem 40 episódios avaliáveis da T1 à T7, então só um modelo com sinal forte seria aprovado com folga. Reprovar no critério estatístico significa "sem prova estatística", não "inútil" ([decisão sobre o critério de aprovação](decisoes.md#d21)).

**Critérios de sucesso do negócio** ([decisão sobre os critérios de sucesso](decisoes.md#d23)). O "negócio" aqui é o portfólio: o que faz o projeto valer a pena como peça de trabalho, independentemente de o modelo funcionar. Todos se ligam ao objetivo principal.

| Critério | Como se mede | Quem julga |
|---|---|---|
| Reprodutível, em dois níveis | (1) a partir das variáveis publicadas: quem seguir o README refaz o modelo, a avaliação e os resultados; (2) a partir das legendas: quem refizer a coleta (`references/coleta.md`) chega às mesmas variáveis, desde que as legendas no YouTube continuem iguais | a autora, num ambiente limpo; qualquer pessoa pode repetir |
| Honesto | o critério de aprovação e cada decisão estão registrados em `docs/decisoes.md` com data anterior ao resultado, e o resultado final é publicado como saiu, aprovado ou não | verificável pelas datas do registro |
| Compreensível | quem não conhece o programa lê só o README e consegue dizer, com as próprias palavras, a pergunta do projeto e o resultado | um leitor de fora, **a definir**; é um critério subjetivo |

## 1.2 Avaliação da situação

### Inventário de recursos

| Tipo | O que há |
|---|---|
| Pessoas | Jéssica Coelho: autora, executa o trabalho e toma todas as decisões. Claude (assistente de IA) como parceiro técnico: explica, propõe e executa tarefas, sempre com a aprovação dela |
| Dados | legendas de 68 vídeos (T1 a T8), cerca de 5,8 MB, coletadas em 07/12/2026; tabela de progresso da wiki de fãs (8 temporadas, 80 participantes); tabelas derivadas em `data/processed/` |
| Computação | computador pessoal da autora; os dados são pequenos (cerca de 6 MB), então não exigem máquina especial |
| Programas | Python com pandas, numpy e Jupyter (`requirements.txt`; scikit-learn e matplotlib entram quando a modelagem e os gráficos começarem); Git e GitHub; navegador para coletar as legendas (`coleta/`) |
| Disponibilidade e prazo | versão 1 publicada até 20/12/2026 (uma semana a partir de 13/12), prazo definido pela autora ([decisão sobre o prazo](decisoes.md#d24)). Horas por semana: **a definir** |

### Requisitos e restrições

**Outros requisitos.** A previsão só pode usar o que foi dito até o fim do episódio (sem vazamento, [decisão sobre vazamento](decisoes.md#d15)); a wiki é só gabarito ([decisão sobre o gabarito](decisoes.md#d6)); as legendas completas não são publicadas e a wiki é citada com crédito ([decisão sobre os dados publicados](decisoes.md#d12)).

As legendas completas não são publicadas, por serem conteúdo do canal. A wiki de fãs é citada com crédito, conforme a licença CC BY-SA ([decisão sobre os dados publicados](decisoes.md#d12)).

**Uso dos dados.** O guia pede confirmar que os dados podem ser usados. Para a wiki, a licença permite com crédito. Para as legendas, **não está confirmado** (ver a tabela de riscos).

### Premissas e riscos

| Premissa ou risco | Consequência | Como é tratado |
|---|---|---|
| A fala anuncia quem foi para o Flop e quem venceu ou se salvou | Sem isso, não há variáveis de desempenho nem referência | Confirmado ao explorar a fala (tarefa 2.3 do guia): ela identifica o Flop nos 17 episódios da amostra ([decisão sobre a conferência por amostra](decisoes.md#d19)) |
| As legendas automáticas escrevem os nomes pelo som | Menções perdidas ou atribuídas à pessoa errada | Dicionário de nomes com regra de validação ([decisão sobre o dicionário de nomes](decisoes.md#d9)) |
| Só as temporadas 3 e 4 indicam quem fala | Não dá para separar jurados, apresentador e participantes | Variáveis que não dependem de quem fala ([decisão sobre quem fala](decisoes.md#d10)) |
| Base pequena: 40 episódios avaliáveis da T1 à T7 e 3 na T8 | Uma temporada sozinha (4 a 7 episódios) ou a T8 não bastam para distinguir o modelo do acaso | Critério de aprovação calculado sobre a T1 à T7 juntas ([decisão sobre o critério de aprovação](decisoes.md#d21)); homologação separada na T8 ([decisão sobre as etapas de avaliação](decisoes.md#d14)) |
| Gabarito vindo de uma wiki de fãs | Possíveis erros no alvo | Casos duvidosos conferidos nas legendas ([decisão sobre o gabarito](decisoes.md#d6)) |
| Formatos variam entre temporadas | Regras de anúncio e de Flop diferentes | Episódios especiais marcados ([decisão sobre semifinais sem Flop](decisoes.md#d3) e [sobre a repescagem](decisoes.md#d4)) |
| Prazo de uma semana (até 20/12/2026) | A fase de preparação dos dados (dicionário de nomes, variáveis da fala) pode tomar mais tempo que o previsto | Escopo da versão 1 limitado à homologação nos episódios 1 a 6 da T8; previsão ao vivo fica para depois ([decisão sobre o prazo](decisoes.md#d24)) |
| A temporada 8 ainda está em andamento (11 episódios mais final ao vivo, um por semana) | A previsão ao vivo não cabe no prazo | Fora do escopo da versão 1; descrita no plano de monitoramento (tarefa 6.2) |
| As legendas podem mudar no YouTube | Quem refizer a coleta pode obter texto diferente | Registrada a data da extração (07/12/2026); ver [decisão sobre os critérios de sucesso](decisoes.md#d23) |
| Direito de usar as legendas do canal | Possível restrição de uso | Os Termos do YouTube proíbem acesso automatizado e reprodução do conteúdo sem permissão escrita. Legendas completas não vão para o GitHub; o risco é registrado com transparência no README e a coleta é documentada como foi feita ([decisão sobre o direito de usar as legendas](decisoes.md#d25)) |

### Custos e benefícios

O projeto custa uma semana do meu tempo (13 a 20/12/2026) e nenhum dinheiro: roda no meu computador, com programas gratuitos e dados públicos. O custo que não consigo medir é o risco de usar as legendas do YouTube, tratado na [decisão sobre o direito de usar as legendas](decisoes.md#d25). O benefício é uma peça de portfólio que mostra o problema, o método e as decisões de ponta a ponta, e que vale mesmo se o modelo não passar no teste: um resultado negativo, publicado como saiu, também é resultado. Não há retorno financeiro a medir.

### Terminologia

#### Do programa

| Termo | Significado |
|---|---|
| Flop | prova em que as piores do episódio disputam entre si; o júri elimina uma delas |
| Candidata | participante que ainda pode ser a eliminada ao fim do episódio: foi para o Flop e não foi anunciada como vencedora nem salva |
| Salva / venceu | resultado anunciado no Flop: quem se salvou e quem ganhou a prova |
| Semifinal sem Flop | episódio de fim de temporada em que a eliminação não passa por Flop |
| Repescagem | episódio em que participantes eliminadas voltam a disputar |
| Gabarito | a resposta certa de cada episódio (quem saiu), vinda da wiki de fãs |
| Legenda automática | texto gerado pelo YouTube a partir do áudio, sem revisão; escreve os nomes pelo som |

#### Da análise de dados

| Termo | Significado |
|---|---|
| Unidade de análise | o que cada linha da tabela representa: uma participante em um episódio |
| Alvo | o que se quer prever: se a participante foi eliminada naquele episódio |
| Vazamento | quando o modelo recebe, sem querer, a resposta (por exemplo, o episódio seguinte, que anuncia quem saiu) |
| Palpite aleatório | escolher a eliminada ao acaso entre as candidatas; é a régua de comparação do modelo |
| Escore de Brier | mede o erro das probabilidades que o modelo dá a cada candidata; quanto menor, melhor |
| Teste de permutação | embaralha as respostas muitas vezes para ver se o resultado real é melhor do que o acaso explicaria |
| Valor de p | chance de o acaso produzir um resultado tão bom quanto o observado; abaixo de 0,05 conta como prova estatística |
| Desenvolvimento, homologação, produção | treinar e testar nas T1 a T7; teste final único na T8; previsão ao vivo em episódios novos |
| CRISP-DM | método de seis fases usado para organizar o projeto |

## 1.3 Metas de mineração de dados

### O objetivo como problema de dados

**Tipo de problema:** classificação (foi eliminada ou não), com uma probabilidade para cada candidata do episódio.

| Elemento | Definição |
|---|---|
| Unidade de análise | uma participante em um episódio |
| Alvo | foi eliminada naquele episódio? (sim/não) |
| Entrada do modelo | só a transcrição: do episódio em questão e dos anteriores |
| Gabarito | tabela da wiki de fãs, conferida com as legendas ([decisão sobre o gabarito](decisoes.md#d6)); nunca usada como entrada |
| Momento da previsão | ao fim do episódio N, como quem acabou de assistir; o episódio N+1, que anuncia a saída, nunca é usado ([decisão sobre vazamento](decisoes.md#d15)) |
| Episódio da eliminação | aquele em que a participante perdeu o Flop, não o do anúncio ([decisão sobre a unidade de análise](decisoes.md#d5)) |

### Escopo

- **Temporadas 1 a 8.** Da temporada 8, em exibição na coleta, entram os episódios 1 a 6 ([decisão sobre a temporada 8](decisoes.md#d7)).
- **Semifinais sem Flop:** entram, marcadas e avaliadas também à parte ([decisão sobre semifinais sem Flop](decisoes.md#d3)), exceto as que revelam as finalistas no próprio vídeo (T3 ep. 8, T4 ep. 8, T6 ep. 10, T7 ep. 8), que saem ([decisão sobre os episódios que revelam a final](decisoes.md#d20)).
- **Repescagem:** não é prevista, mas sua fala serve aos episódios seguintes ([decisão sobre a repescagem](decisoes.md#d4)).
- **Episódios em que a saída é dita no próprio vídeo:** marcados e fora da avaliação, porque neles a resposta está na entrada ([decisão sobre vazamento](decisoes.md#d15)).

### Critérios de sucesso de mineração de dados

- **Métrica e critério de aprovação ([decisão sobre o critério de aprovação](decisoes.md#d21)):** escore de Brier, o erro das probabilidades que o modelo dá às candidatas à eliminação (menor é melhor). O modelo é aprovado se o Brier médio nas T1 a T7 for melhor que o do palpite aleatório, por teste de permutação com p < 0,05.
- **Referência:** o acerto esperado de um palpite aleatório entre as participantes do Flop que não foram anunciadas como vencedoras ou salvas, isto é, o que qualquer espectador sabe ao terminar o episódio. O Brier do palpite aleatório é a referência do critério ([decisão sobre o critério de aprovação](decisoes.md#d21)).
- **Etapas:**

| Etapa | Dados | Uso |
|---|---|---|
| Desenvolvimento | temporadas 1 a 7 | treina em seis temporadas e testa na que ficou de fora, uma de cada vez |
| Homologação | temporada 8, eps. 1 a 6 (3 avaliáveis, [decisão sobre a homologação](decisoes.md#d18)) | avaliada uma única vez, com o modelo já fechado |
| Produção | episódios ainda não exibidos | previsão ao vivo, quando o modelo estiver maduro |

**Pendente:** o teste atual pode aprovar um modelo com erro maior que o do palpite aleatório. A correção proposta, ainda não decidida, exige também erro menor que o do palpite.

## 1.4 Plano do projeto

O projeto segue as 6 fases do CRISP-DM, com as tarefas e os produtos definidos no guia oficial (CRISP-DM 1.0). Só a fase em andamento tem tarefas detalhadas; a seguinte é detalhada quando a anterior termina.

### Ordem de trabalho ([decisão sobre a ordem de trabalho](decisoes.md#d26))

1. Problema e métrica. 2. Dados. 3. Teste de sinal mais simples (a candidata mais citada é quem sai?), exploratório. 4. Primeira linha completa, com menções cruas e modelo simples. 5. Melhorar: dicionário de nomes, desempenho na fala e histórico, decididos antes de olhar o resultado. 6. Avaliar na T8, relatório e README. As tarefas do guia do CRISP-DM servem de etiqueta de documentação para cada passo. O quadro mostra o status de cada passo.

### Dependências entre as tarefas

| Tarefa | Precisa estar pronta antes | Por quê |
|---|---|---|
| 2.3 e 2.4 (fechar) | — | dizem se a fala basta e que limpeza falta |
| 3.2 Limpar (dicionário de nomes) | 2.4 | as menções só valem se os nomes forem achados |
| 3.3 Construir (variáveis) | 3.2 | variáveis de menção e de desempenho usam o dicionário |
| 3.4 e 3.5 (tabela final) | 3.3 | juntam as variáveis ao gabarito |
| 4.2 Desenho do teste | 3.5 | usa a tabela final |
| 4.3 Modelo | 4.2 | treina e testa conforme o desenho |
| 5.1 Avaliação | 4.3 | compara com o palpite aleatório; a T8 é usada uma única vez |
| 6.x Implantação | 5.1 | o relatório conta o resultado, qualquer que seja |

A fase 3 é o caminho mais longo e o maior risco para o prazo ([decisão sobre o prazo](decisoes.md#d24)). Se a fala não bastar, o plano volta da 5 para a 3, como mostra o quadro.

### Durações e pontos de revisão

- **Prazo:** versão 1 até 20/12/2026. Duração de cada etapa: **a definir**.
- **Revisão:** ao fechar cada fase, um agente independente, só de leitura, confere os produtos contra o guia.

### Avaliação inicial de ferramentas e técnicas

| Necessidade | Ferramenta | Situação |
|---|---|---|
| Tabelas e contagens | Python 3.10, pandas, numpy | em uso desde a fase 2 |
| Modelo de probabilidade | scikit-learn (candidata: regressão logística) | escolha final na tarefa 4.1; não testada ainda |
| Avaliação | `previsao_cdb/avaliacao.py` (Brier e teste de permutação) | pronto e simulado ([decisão sobre o critério de aprovação](decisoes.md#d21)) |
| Gráficos e relatório | matplotlib e Jupyter | Jupyter em uso; matplotlib ainda sem uso (nenhum gráfico gerado) |
| Versionamento | Git e GitHub | em uso; commits só com autorização |

Esta tabela só lista o que já usamos. Ainda não há critérios de seleção nem alternativas comparadas, que o guia pede; falta fazer.

## Estado do projeto — 13/12/2026

Das 24 tarefas do guia: **2 feitas, 7 parciais, 15 não iniciadas.** Uma tarefa só conta como feita quando o produto pedido pelo guia existe. Prazo da versão 1: 20/12/2026.

| Fase | Tarefa | Estado | Produto que comprova / o que falta |
|---|---|---|---|
| 1 | 1.1 Objetivos do negócio | parcial | seção 1.1 deste documento; falta definir o leitor de fora que julga "compreensível" |
| 1 | 1.2 Avaliar a situação | parcial | seção 1.2 deste documento; faltam as horas por semana e confirmar o uso das legendas |
| 1 | 1.3 Metas de mineração | parcial | seção 1.3 e `previsao_cdb/avaliacao.py`; falta decidir a correção do critério (ver "Próximo passo") |
| 1 | 1.4 Plano do projeto | parcial | seção 1.4; faltam durações, entradas e saídas por etapa, pontos de decisão e critérios de escolha de ferramentas |
| 2 | 2.1 Coletar os dados | feita | `references/coleta.md`, `coleta/`, `data/raw/` |
| 2 | 2.2 Descrever os dados | feita | notebook 02 e `data/interim/2_2_*.csv` |
| 2 | 2.3 Explorar os dados | parcial | notebook 02 e `data/interim/2_3_conferencia_flop_amostra.csv`; falta o teste de sinal e o relatório de achados |
| 2 | 2.4 Qualidade dos dados | parcial | notebook 02 e `data/interim/2_4_mencoes_*.csv`; falta `2_4_qualidade_das_legendas.csv` e as soluções |
| 3 | 3.1 a 3.5 | não iniciadas | não existe notebook 03; `base_treino.csv` usa o histórico da wiki, que saiu do objetivo |
| 4 | 4.1, 4.3, 4.4 | não iniciadas | — |
| 4 | 4.2 Desenho do teste | parcial | seção 1.3 deste documento e `avaliacao.py`; falta o documento da tarefa e as candidatas por episódio |
| 5 | 5.1 a 5.3 | não iniciadas | — |
| 6 | 6.1 a 6.4 | não iniciadas | — |

**Agora:** nenhuma tarefa em execução. **Próximo passo (proposto, aguarda ok):** corrigir o critério de aprovação antes de qualquer modelo rodar. O código atual compara o modelo com ele mesmo embaralhado e pode aprovar um modelo pior que o palpite aleatório (simulação de 13/12: 26 acertos em 40, erro 0,58 contra 0,50 do palpite, p = 0,039). A correção proposta exige também que o erro médio seja menor que o do palpite aleatório.

**Caminho crítico:** definir as candidatas de cada episódio (quem está no Flop e não foi anunciada como salva ou vencedora). Hoje só 13 dos 40 episódios avaliáveis das T1 a T7 têm isso anotado, e a anotação guarda só quantas são, não quais. Sem isso não há base mínima, modelo nem teste.

**Bloqueios e abertos:** o "Como rodar" do README falha sem as legendas (que não estão no GitHub); a migração de estrutura ainda não foi publicada; o gabarito da wiki foi conferido só por amostra; a regra 8 em 10 do dicionário de nomes não foi testada.

**Prazo:** versão 1 publicada até 20/12/2026, com as seis fases completas, o teste nas T1 a T7 e a homologação na T8 (episódios 1 a 6). Previsão ao vivo dos episódios seguintes fica como continuação (decisão sobre prazo e escopo da versão 1).
