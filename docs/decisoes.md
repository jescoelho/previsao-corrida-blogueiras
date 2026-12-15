# Registro de decisões

> **Papel:** registro de cada decisão (data, opções, motivo) e, no topo, a lista das que estão em vigor.  
> **Escopo:** cobre decisões e seus motivos; não cobre o estado das tarefas nem o código.  
> **Tarefa do guia:** transversal (apoia 1.4 e 5.2).  
> **Atualizado em:** 14/12/2026 · **Atualize quando:** toda decisão nova ou substituída, no mesmo dia, incluindo o bloco "Decisões em vigor".


Cada decisão do projeto, na ordem em que foi tomada, com as opções consideradas e o motivo da escolha. O número entre parênteses é a tarefa (ou a fase) do plano CRISP-DM em que a decisão aconteceu. Até 13/12/2026 as tarefas da fase 2 tinham numeração própria; a correspondência com a numeração oficial do guia está na D22.

Registrar as decisões **antes** de ver o resultado final serve para mostrar que as escolhas não foram ajustadas para favorecer o resultado.

## Decisões em vigor (resumo; o texto completo de cada uma está abaixo)

- **Objetivo (decisões 13 e 30):** dar a chance de cada candidata sair, só pelo que se falou até ali; a wiki é o gabarito e, além disso, só a lista de nomes do elenco (decisão 47). O leitor é alguém curioso, sem conhecimento de dados.
- **Critério de aprovação (decisões 21 e 30):** nas T1 a T7, o escore de Brier médio precisa ser menor que o do palpite por igual **e** passar no teste de permutação (p < 0,05). O código que faz essa conta será escrito na modelagem (decisão 44).
- **Avaliação por etapas (decisão 14):** desenvolvimento nas T1 a T7, homologação na T8 usada uma única vez, produção ao vivo depois.
- **Momento da previsão e vazamento (decisão 15):** a previsão usa o episódio N inteiro e os anteriores, nunca o seguinte.
- **Episódios fora da avaliação (decisões 15 e 20):** T1 ep. 4, T6 ep. 5, T8 ep. 6 e as semifinais T3 ep. 8, T4 ep. 8, T6 ep. 10 e T7 ep. 8, porque a saída é dita no próprio vídeo. As demais semifinais sem Flop entram e são avaliadas também à parte (decisão 3).
- **Unidade e alvo (decisão 5):** participante por episódio; a eliminação pertence ao episódio em que ela perdeu o Flop, não ao do anúncio.
- **Gabarito (decisão 6):** a tabela da wiki de fãs diz quem saiu.
- **Coleta de episódios novos (decisão 40):** manual, vídeo por vídeo, sem robô; a coleta original não é alterada.
- **Nomes na legenda automática (decisão 41):** a qualidade é medida comparando as duas legendas, sem conferência manual; cada participante terá uma lista de grafias (regra da decisão 9).
- **Código anterior ao recomeço (decisão 42):** o código e a tabela de modelagem que usavam a wiki como informação foram apagados; a base será construída na preparação, a partir da fala.
- **O que está fora das regras (decisão 44):** é reavaliado e fica ou sai; saíram o código da nota de erro, que nada usava, e a tabela do Flop preenchida à mão. A exploração usa a wiki para saber quem estava no Flop, só para explorar.
- **O que a exploração responde (decisão 45):** se dá para contar cada candidata, sem olhar quem saiu; a comparação espera a lista de nomes.
- **Prévia do próximo episódio (decisão 46):** fica na fala do episódio. Exceção: a segunda tentativa do modelo (decisão 50) a retira da entrada.
- **Nomes do elenco (decisão 47):** a wiki diz quem participa de cada temporada, para saber quem procurar na fala; quem está no Flop e quem saiu não entram no palpite.
- **Nomes dos arquivos (decisão 43):** tabelas e notebooks pela tarefa, código pelo assunto, programas de navegador por ação, coisa e lugar; a regra está no README.
- **Pistas (decisão 39):** como foi no episódio, como vinha indo, quanta atenção recebeu e quanto movimenta o programa (hipótese: quem movimenta mais sai menos).
- **Candidatas na descrição (decisão 38):** contadas pela wiki, de forma provisória e só para descrever; o palpite continua usando apenas a fala.
- **Entendimento dos dados recomeçado (decisão 37):** coleta e dados ficam; um notebook por tarefa (`02a_descricao`, `02b_qualidade`, `02c_exploracao`), conclusões em um único texto. Substitui, nesta fase, o "um notebook por fase" das decisões 17 e 28.
- **Finais (decisão 36):** não são previstas; prever a vencedora fica como extensão futura.
- **Desistência (decisão 35):** não conta como eliminação.
- **Eliminação dupla (decisão 34):** o episódio recebe nota, com as duas como eliminadas.
- **Episódio sem eliminação (decisão 33):** não recebe nota; a fala dele continua valendo para os seguintes; o resultado lista quais foram.
- **Quem lê o Flop (decisão 48):** um assistente de IA lê a fala de cada episódio e diz quem está no Flop, se incluir todas as do Flop em pelo menos 36 dos 40 episódios com Flop das temporadas 1 a 7; a mesma forma vale na homologação e ao vivo.
- **Pistas da segunda tentativa (decisão 50):** citações no episódio, citações antes, vezes no Flop, saldo de elogios e críticas dos jurados na prova principal e na entrega do Flop (erro de briefing conta como a mais criticada). Quem é salva no episódio fica com 0%. A segunda também não passou, e não entram mais pistas na versão 1.
- **Primeira tentativa de modelo (decisão 49):** três pistas (fatia das citações no episódio, fatia nos episódios anteriores, vezes no Flop antes) num modelo que divide 100% entre as candidatas; cada tentativa fica registrada. A primeira não passou.
- **Flop não dito (decisão 32):** se a fala não diz quem está no Flop, todas que ainda estão na competição, pelo que se falou até ali, viram candidatas.
- **Repescagem (decisão 4):** não é alvo de previsão; a fala dela alimenta os episódios seguintes.
- **Temporada 8 (decisão 7):** entram os episódios 1 a 6, como homologação; o resto é produção ao vivo, fora da versão 1.
- **Nome (decisão 8):** nome atual (Mhanuela, com H) para identificar e relatar; o nome usado na época, para buscar nas legendas. O nome antigo não é escrito em nenhum arquivo do repositório: fica só num arquivo da máquina local.
- **Dicionário de nomes (decisão 9):** uma variação entra se 8 de 10 ocorrências sorteadas forem a participante; sem forma confiável, "sem dado", nunca zero.
- **Quem fala (decisão 10):** as variáveis de fala não dependem de saber quem fala.
- **Variáveis iniciais (decisão 16):** desempenho anunciado na fala, menções e o histórico delas.
- **Conferência por amostra (decisão 19):** a fala foi conferida em 17 episódios sorteados; a extração completa é por código na fase 3.
- **Código e documentos (decisões 11, 17, 28 e 37):** um notebook por tarefa que exige código; fases sem código ficam em texto em `docs/`; código reutilizável em `previsao_cdb/`.
- **Dados que não vão ao GitHub (decisões 12 e 25):** legendas completas ficam fora; a wiki é citada com crédito; o risco com os termos do YouTube está registrado.
- **Plano e sucesso (decisões 22, 23 e 30):** plano a partir do guia; o projeto deve ser honesto, refazível e compreensível (quem julga: decisão 31); sem prazo por enquanto.
- **Fases recomeçadas (decisão 30):** os dados coletados ficam; um texto por fase em `docs/`, com as tarefas do guia como títulos; só a próxima fase é detalhada. Substitui as decisões 24, 26 e 27.
- **Estrutura do repositório (decisão 28):** modelo Cookiecutter Data Science adaptado; regras de escopo no README.
- **Sistema de trabalho e contexto (decisões 29 e 30):** o andamento fica no quadro, não mais em um texto de `docs/`; uma meta por dia e revisão independente no fim de cada fase.


---

<a id="d1"></a>
### D1. Objetivo do projeto (1.1) — 07/12/2026

> **Substituída por D13.**

**Decisão:** avaliar em que medida o conteúdo falado nos episódios contém informação preditiva sobre a eliminação de participantes, além do desempenho nas provas.

**Por quê:** o desempenho nas provas (quem foi para o Flop, histórico de vitórias) já prevê boa parte das eliminações. A pergunta interessante é se a fala acrescenta algo a isso, e não apenas se é possível prever.

<a id="d2"></a>
### D2. Critério de sucesso (1.2) — 07/12/2026

> **Substituída por D14.**

**Decisão:** a fala só "ajuda" se:

1. o modelo com fala acertar mais que o modelo sem fala em **pelo menos 6 das 8 temporadas**; e
2. a melhora, comparada episódio a episódio, se mantiver ao **reamostrar os episódios milhares de vezes** (*bootstrap*: sortear episódios com reposição e recalcular a diferença, para ver se ela continua acima de zero em ao menos 95% dos sorteios).

Os episódios 1 a 3 de cada temporada, quando ainda quase não há histórico, são analisados à parte, de forma descritiva.

**Opções consideradas:** (A) qualquer melhora na taxa de acerto geral; (B) melhora estatisticamente significativa só no geral; (C) a combinação acima.

**Por quê C:** com cerca de 53 episódios avaliados, um único acerto a mais muda a taxa em cerca de 2 pontos percentuais. Uma melhora "no geral" pode vir de uma temporada só. Exigir consistência entre temporadas e estabilidade no bootstrap protege contra conclusões tiradas do acaso.

<a id="d3"></a>
### D3. Semifinais sem Flop (1.3) — 07/12/2026

**Decisão:** entram na avaliação, marcadas como "episódio sem Flop" e avaliadas também à parte. *Revista na 2.4 (ver D20): as que revelam as finalistas no próprio vídeo saem da avaliação.*

**Por quê:** são eliminações reais, mas com outra dinâmica (sem prova de Flop). Misturá-las sem marcação distorceria a comparação.

<a id="d4"></a>
### D4. Repescagem (1.3) — 07/12/2026

**Decisão:** o episódio de repescagem **não** é um alvo de previsão. Mas a fala dele é usada para os episódios seguintes, e quem volta mantém o histórico acumulado, com uma marca "voltou".

**Opções consideradas:** excluir a repescagem por completo; incluí-la como um episódio normal.

**Por quê:** ninguém é eliminado por Flop na repescagem, então não há o que prever ali. Mas o que se fala nela (quem volta, como volta) pode influenciar os episódios seguintes.

<a id="d5"></a>
### D5. Convenção do episódio de saída (2.2) — 07/12/2026

**Decisão:** a eliminação pertence ao episódio em que a participante **perdeu o Flop**, e não ao episódio em que a saída foi anunciada (que é o seguinte).

**Por quê:** é o que a wiki usa, e evita vazamento: o anúncio acontece no começo do episódio seguinte, depois do momento em que a previsão é feita.

<a id="d6"></a>
### D6. A wiki é o gabarito (2.2) — 07/12/2026

**Decisão:** a tabela da wiki é o gabarito de quem saiu em cada episódio.

**Evidência:** nos 4 casos em que um rascunho anterior discordava da wiki (T1 Mariana, T3 Paloma Barbiezinha, T8 Aysha, T8 eps. 5–6), a legenda confirmou a wiki. Ver notebook 02, seção 2.2.

<a id="d7"></a>
### D7. Escopo da T8 (1.3, revista na 2.2 e em D14) — 07/12/2026

**Decisão:** da temporada 8, em exibição na coleta, entram os eps. 1 a 6. Eles formam a etapa de homologação (D14). Os episódios seguintes ficam para a etapa de produção, a previsão ao vivo, que começa quando o ep. 7 (repescagem) for ao ar.

**Por quê:** a análise principal não depende do ep. 7 (ver D4), então não há motivo para esperar por ele.

<a id="d8"></a>
### D8. Nome da participante Mhanuela com H (2.2) — 07/12/2026

**Decisão:** separar dois usos do nome.

- **Na busca nas legendas (modelo):** vale o nome usado **na época do programa**, porque é o que aparece na fala. Ele entra como variação no dicionário de nomes (D9).
- **Na identificação e nos relatórios:** a participante é identificada pelo nome atual, **Mhanuela com H**, como na wiki, e é assim que aparece em tabelas, gráficos e textos.

<a id="d9"></a>

**Ressalva (14/12/2026):** as legendas usam o nome que a participante usava na época da temporada 1, então a busca por ele é necessária. Por respeito, ele não é publicado: fica em `data/raw/nomes_anteriores.csv`, que o Git ignora. **Limite:** quem clonar o projeto sem esse arquivo não reproduz as contagens dela; o número publicado é o calculado com ele.

### D9. Dicionário de nomes: regra para grafias e apelidos (2.3; aplicada na fase 3) — 07/12/2026

**Decisão:** o dicionário inclui, além do nome oficial, apelidos e grafias da legenda. Uma variação entra se **pelo menos 8 de 10 ocorrências sorteadas** forem de fato a participante. Quando não houver forma confiável (caso da Ella, escrita igual ao pronome "ela"), as variáveis de fala dela ficam como **"sem dado"**, e não zero. A lista final é validada pela autora.

**Opções consideradas:** só o nome oficial; incluir todas as grafias parecidas sem checar.

**Por quê:** só com o nome oficial, 44% das participantes em jogo ficam sem nenhuma menção num episódio, e de forma desigual: somem justamente as de nome estilizado. Incluir variações sem checar troca o problema por menções falsas ("ela", "well"). Zero diria ao modelo "ninguém falou dela", o que seria falso; "sem dado" é a informação honesta. Ver notebook 02, seção 2.3.

<a id="d10"></a>
### D10. Não usar a informação de quem fala (2.3) — 07/12/2026

**Decisão:** as variáveis de fala não vão depender de saber quem está falando (jurada, apresentador ou participante).

**Por quê:** só as temporadas 3 e 4 marcam quem fala. Variáveis que existem em apenas 2 das 8 temporadas não permitiriam treinar e avaliar o modelo de forma comparável entre temporadas.

<a id="d11"></a>
### D11. Organização do código (transversal) — 07/12/2026

**Decisão:** um notebook por fase do CRISP-DM em `notebooks/`, que conta a análise com texto e resultados, e a lógica reutilizável em `src/`. Nenhuma análise fica fora do repositório. As decisões ficam neste arquivo.

**Opções consideradas:** só scripts `.py`, sem notebooks.

**Por quê:** os notebooks mostram o raciocínio e os resultados lado a lado, que é o que quem avalia o portfólio lê; o `src/` evita duplicar código entre notebooks e scripts.

<a id="d12"></a>
### D12. Dados que não vão para o GitHub (1.4) — 07/12/2026

**Decisão:** as legendas completas não são publicadas, porque são conteúdo do canal. A wiki de fãs é citada com crédito, conforme sua licença (CC BY-SA). Os notebooks mostram só trechos curtos das legendas, como evidência.

---

## Revisão do objetivo — 07/12/2026

As decisões D1 e D2 partiam de uma pergunta comparativa: se a fala acrescenta informação ao desempenho registrado na wiki. A intenção original do projeto, porém, é outra: prever a eliminação **a partir das transcrições**. As decisões abaixo registram essa redefinição. D1 e D2 ficam acima, marcadas como substituídas, para manter o histórico.

<a id="d13"></a>
### D13. Objetivo (1.1, substitui D1) — 07/12/2026

**Decisão:** prever, a cada episódio, qual participante será eliminada, usando como dado de entrada **apenas a transcrição dos vídeos**. A wiki de fãs é usada só como gabarito (quem de fato saiu), nunca como entrada do modelo.

**Por quê:** é a pergunta original do projeto. Usar a wiki como entrada misturaria duas fontes e deixaria de responder o que a fala, sozinha, permite prever.

**Consequência:** a linha de base que usava o histórico de provas da wiki (`src/baseline.py`) foi removida do repositório.

<a id="d14"></a>
### D14. Avaliação (1.2, substitui D2) — 07/12/2026

**Decisão:** começar com uma avaliação enxuta.

- **Métricas:** *top-1* (a participante apontada como mais provável foi a eliminada), principal; e *top-2* (a eliminada estava entre as duas mais prováveis). *Revisto em 13/12/2026 (D21): o top-1 e o top-2 saíram da avaliação e a métrica passou a ser o escore de Brier.*
- **Referência:** o acerto esperado de um palpite aleatório entre as participantes do Flop que **não** foram anunciadas como vencedoras ou salvas ao fim do episódio. Ela representa o que qualquer espectador sabe ao terminar de assistir. O resultado do modelo é reportado ao lado dela, sem critério de aprovação.
- **Etapas, como numa esteira de desenvolvimento:**
  - *desenvolvimento:* temporadas 1 a 7, treinando em seis e testando na que ficou de fora, uma de cada vez;
  - *homologação:* temporada 8 (eps. 1 a 6), guardada sem uso e avaliada uma única vez, com o modelo já fechado;
  - *produção:* previsão de episódios ainda não exibidos, quando o modelo estiver maduro (fase 6).

**Opções consideradas:** critério de aprovação contra uma referência (vencer em pelo menos 6 de 7 temporadas, com *bootstrap*); meta fixa de acerto; comparação com palpites de fãs.

**Por quê:** um número de acerto isolado não diz se o modelo é bom; a referência dá a escala. A esteira separa os dados usados para desenvolver o modelo dos usados para avaliá-lo de forma independente. Critérios mais rigorosos podem ser adicionados depois, se necessário.

<a id="d15"></a>
### D15. Momento da previsão e vazamento (1.3) — 07/12/2026

**Decisão:** a previsão é feita **ao fim do episódio N**, com a transcrição completa dele, inclusive o anúncio de quem venceu ou se salvou do Flop. A transcrição do episódio N+1, em que a eliminação é anunciada, nunca é usada. Episódios em que a eliminação é dita no próprio vídeo (identificados até agora: T6 ep. 5, T8 ep. 6 e, desde a tarefa 2.4, T1 ep. 4 e as semifinais sem Flop T3 ep. 8, T4 ep. 8, T6 ep. 10 e T7 ep. 8) ficam marcados e fora da avaliação. A lista fica em `previsao_cdb/dados.py` (`SAIDA_DITA_NO_VIDEO`).

**Correção (15/12/2026):** em várias temporadas a saída é anunciada no fim do próprio episódio N, mas como "é você", sem o nome na legenda. O nome não entra pela fala; depois do anúncio vem só a chamada do episódio seguinte.

**Opções consideradas:** cortar a transcrição no anúncio do Flop ou antes do resultado do Flop, o que exigiria mapear as partes de cada episódio.

**Por quê:** reproduz a situação de quem acabou de assistir ao episódio. Com a wiki fora da entrada (D13), não há mais um modelo sem fala com menos informação a ser comparado, então não é preciso cortar o vídeo. O que continua proibido é usar a resposta: o episódio seguinte e os casos em que a saída é dita.

<a id="d16"></a>
### D16. Primeiras variáveis extraídas da fala (fase 3) — 07/12/2026

**Decisão:** começar com três grupos de variáveis por participante e episódio:

1. **desempenho anunciado na fala:** venceu a prova, foi para o Flop, venceu ou se salvou do Flop;
2. **menções:** quantas vezes o nome dela é dito no episódio;
3. **histórico:** os dois grupos acima acumulados nos episódios anteriores (1 a N−1).

Ficam para depois: o tom das palavras ditas perto do nome (análise de sentimento) e representações automáticas do texto por modelos de linguagem.

**Por quê:** são contagens simples, fáceis de conferir e de explicar. As mais complexas só entram se as simples não bastarem.

<a id="d17"></a>
### D17. Fases sem código ficam em texto (1.4, ajusta D11) — 07/12/2026

**Decisão:** uma fase que não exige código é documentada como texto em `docs/`, numerado pela fase (ex.: `docs/01_entendimento_do_negocio.md`, que reúne contexto, objetivo, escopo, avaliação, premissas e riscos, restrições e plano). Só as fases com código têm notebook em `notebooks/`.

**Opções consideradas:** um notebook `01` em `notebooks/`; uma seção a mais no README.

**Por quê:** um notebook sem código seria só texto, num formato pensado para código; e o README ficaria longo demais, misturando apresentação com documentação de método.

<a id="d18"></a>
### D18. Critério de aprovação: decidir depois da tarefa 2.4 (1.2, complementa D14) — 07/12/2026

*Resolvida em 13/12/2026: o critério foi fixado na D21.*

**Decisão:** o critério de aprovação do modelo só será fixado depois da tarefa 2.4, que verifica se a fala permite identificar quem foi para o Flop e quem venceu ou se salvou dele. Até lá, vale a D14 (resultado reportado ao lado da referência, sem critério).

**Opções consideradas:** (A) fixar agora: top-1 nas T1 a T7 somadas acima da referência da D14, por teste de permutação unilateral com p < 0,05, e temporadas, T8, semifinais sem Flop e top-2 apenas descritivos; (B) decidir depois da 2.4; (C) manter sem critério.

**Por quê B:** o número que o critério exige depende da referência, e a referência depende da 2.4. Uma conta preliminar, feita com a tabela da wiki só como gabarito, mostrou:

- **T1 a T7:** 41 episódios com Flop avaliáveis (40 depois da 2.4, ver D19). Sorteando entre todas as participantes do Flop, o acerto ao acaso é de 40% (top-1). Com essa referência, seriam necessários 22 acertos em 41 (54%) para p < 0,05.
- **Por temporada:** de 4 a 7 episódios avaliáveis. Um acerto muda a taxa em 15 a 25 pontos, então critérios por temporada medem sorte.
- **Homologação (T8, eps. 1 a 6):** só 3 episódios avaliáveis (ep. 2 com desistência e sem eliminação; ep. 5 sem eliminação; ep. 6 com a saída dita no vídeo). Nenhum teste estatístico é possível ali.
- **Top-2:** em 21 dos 41 episódios o Flop tem 2 participantes, e o top-2 acerta sempre. Ele só informa nos Flops de 3 ou mais.
- **Risco:** a referência da D14 tira do sorteio quem foi anunciada como vencedora ou salva do Flop. Se esse anúncio for comum, a referência chega perto de 100% e o critério "superar a referência" deixa de fazer sentido. A 2.4 responde isso.

**Pendência:** essa conta foi feita fora do repositório. *Resolvida em 13/12/2026: o critério foi fixado na D21 (escore de Brier), e a conta de acertos deixou de ser necessária.*

<a id="d19"></a>
### D19. Conferência da 2.4 por amostra (2.4) — 07/12/2026

**Decisão:** a tarefa 2.4 confere a fala numa amostra sorteada (semente 24) de 2 episódios por temporada da T1 à T7, mais os 3 episódios avaliáveis da T8, num total de 17. A extração completa fica para a fase 3, feita por código.

**Opções consideradas:** (A) amostra de 17 episódios; (B) todos os 44 episódios avaliáveis com Flop.

**Por quê A:** a 2.4 pergunta se a fala serve, e uma amostra que cobre todas as temporadas responde isso sem antecipar o trabalho de extração. O sorteio evita escolher sem querer os episódios mais fáceis.

**Resultado** (notebook 02, seção sobre a fala e o Flop, tarefa 2.3 do guia; tabela apagada pela decisão 44; continua no histórico do Git): a fala identifica o Flop nos 17 episódios. Ao fim do episódio sobram 2 candidatas (13 de 16 episódios válidos) ou 3 (3 de 16). A referência da D14 fica em cerca de 47% na amostra, e não perto de 100%. O critério de aprovação foi fixado depois disso (D21); o notebook mostra o que 40 episódios conseguem provar. Achados de vazamento: (1) na T1 ep. 4 o resultado do Flop é anunciado no próprio vídeo ("foi a Renata... você fica", seguido da despedida da Ju); **decidido em 07/12/2026:** o episódio sai da avaliação, como os outros em que a saída é dita no vídeo (D15), e T1–T7 ficam com 40 episódios avaliáveis. (2) Episódios recentes terminam com uma prévia do episódio seguinte (110 a 190 palavras). **Decidido em 07/12/2026: a prévia fica na legenda.** Ela mostra a próxima prova e trechos soltos, sem resultados, e nos 8 episódios da amostra que têm prévia nenhuma das candidatas à eliminação é citada pelo nome nela (a única ocorrência, "ela", é o pronome); portanto não entrega a resposta nem altera a contagem de menções. (3) O episódio que fecha a final revela as finalistas na maioria das temporadas (T1, T3, T4, T6, T7; não na T2 nem na T5), o que conflita com a D3 nas semifinais sem Flop. **Decidido em 07/12/2026:** ver D20.

<a id="d20"></a>
### D20. Semifinais sem Flop que revelam as finalistas saem da avaliação (2.4, revê D3) — 07/12/2026

**Decisão:** as semifinais sem Flop em que o próprio vídeo revela quem vai para a final ficam fora da avaliação, como os outros episódios em que a saída é dita no vídeo (D15). São a T3 ep. 8, T4 ep. 8, T6 ep. 10 e T7 ep. 8, incluídas em `previsao_cdb/dados.py` (`SAIDA_DITA_NO_VIDEO`). As demais semifinais sem Flop (T5 ep. 8, T6 ep. 9 e T7 ep. 7) terminam em "é você", com o nome cortado na edição, e continuam na avaliação, marcadas e avaliadas à parte (D3).

**Opções consideradas:** (A) tirar da avaliação; (B) manter, como dizia a D3.

**Por quê A:** com a resposta dita no vídeo, acertar nesses episódios não mede nada. Como eles não têm Flop, a decisão não muda os 40 episódios com Flop avaliáveis da T1 à T7.

**Como foi conferido:** fim da legenda dos 7 episódios com eliminação e sem Flop (tabela `progresso_wiki_longo.csv`), durante a tarefa 2.4.

<a id="d21"></a>
### D21. Critério de aprovação: escore de Brier contra o palpite aleatório (1.2, completa D14 e D18; tira o top-1 e o top-2) — 13/12/2026

**Decisão:** o modelo é aprovado se o seu **escore de Brier médio** nas temporadas 1 a 7 somadas for melhor que o do palpite aleatório, por teste de permutação unilateral com p < 0,05. É o **único critério de aprovação**. O **top-1 e o top-2 saem da avaliação**: não são critério nem número de apresentação (o top-2 acerta sempre nos episódios com 2 candidatas, 80% do total). Temporadas isoladas, T8 (homologação) e semifinais sem Flop ficam só descritivas.

**O que é o escore de Brier:** para cada candidata à eliminação, mede a diferença entre a probabilidade que o modelo deu e o que aconteceu (1 se foi a eliminada, 0 se não), eleva ao quadrado e soma; depois tira a média dos episódios. Menor é melhor. Um palpite que dá a mesma chance a todas as *k* candidatas tem Brier (*k* − 1) / *k*, cerca de 0,53 nos 40 episódios.

**Opções consideradas:** (A) acertos de primeira contra o sorteio, p < 0,05 (cerca de 25 acertos em 40); (B) ganho mínimo sobre o sorteio (*skill score*), cerca de 23 em 40; (C) sem critério; (D) Brier contra o sorteio.

**Por quê D:** (1) a base é pequena, e contar só acertos e erros desperdiça informação: o Brier também usa a confiança do modelo. Em simulação com 40 episódios, um modelo que acerta 63% das vezes é aprovado em 61% dos casos pela regra de acertos e em 85% pelo Brier, mantendo os falsos positivos em 3% a 5%. (2) O Brier é uma medida "estritamente própria": o melhor para o modelo é informar a probabilidade em que realmente acredita (Gneiting e Raftery, 2007). Testei a probabilidade média dada à eliminada, que tem o mesmo poder, mas recompensa exagerar na confiança, e a descartei. (3) Escolhi o Brier em vez do escore logarítmico porque este castiga muito um único erro grave, e com 40 episódios isso pesa; os dois tiveram o mesmo poder na simulação. (4) O teste de permutação é o recomendado para amostras pequenas na literatura de avaliação de classificadores.

**Limites:** o modelo precisa produzir probabilidades por candidata. Com 40 episódios, só modelos com sinal forte são aprovados com folga (ver tabela no notebook 02, seção 2.4); um modelo razoável pode reprovar, e isso quer dizer "sem prova estatística", não "inútil". A simulação usa um modelo idealizado; o poder real só se conhece na fase 4. O Brier do sorteio (0,53) e o número de episódios serão recalculados na fase 3 com todos os episódios. Código em `previsao_cdb/avaliacao.py`.

<a id="d22"></a>
### D22. Plano refeito a partir das tarefas oficiais do guia CRISP-DM (todas as fases) — 13/12/2026

**Decisão:** o plano do projeto (quadro) passa a seguir as tarefas e os produtos definidos no guia oficial CRISP-DM 1.0, em vez de tarefas numeradas por nós. O trabalho já feito foi mantido e encaixado nas tarefas oficiais; as lacunas foram marcadas. A referência do guia (tarefas, produtos e princípios) está salva no documento `claude/crisp-dm-guia.md` do projeto no Claude, e uma tarefa só conta como feita se o seu produto existe.

**Opções consideradas:** (A) refatorar mantendo o que já foi validado; (B) recomeçar do zero, descartando decisões e código.

**Por quê A:** as decisões, o código e os resultados não dependem de como as tarefas foram numeradas, e o próprio guia trata o processo como iterativo. Recomeçar do zero descartaria trabalho já testado.

**Motivo da mudança:** o plano antigo misturava tarefas de fases diferentes (por exemplo, a "primeira exploração" estava na fase 2 sem que a descrição e a exploração dos dados estivessem completas), e a fase 2 foi dada como concluída sem todos os produtos do guia.

**Correspondência da numeração antiga da fase 2 com a oficial:**

| Antes | Agora |
|---|---|
| 2.1 Inventário | parte de 2.1 Coletar (documento de coleta) e parte de 2.2 Descrever (contagens por temporada) |
| 2.2 Conferência do gabarito | 2.4 Verificar a qualidade dos dados |
| 2.3 Qualidade das legendas | 2.4 Verificar a qualidade dos dados |
| 2.4 A fala diz quem foi para o Flop | 2.3 Explorar os dados |
| 2.5 Primeira exploração (menções) | 2.3 Explorar os dados (ainda não feita) |

As decisões D5 a D10, D18, D19 e D20 mostram a numeração antiga no título; vale esta tabela.

**Situação depois da refatoração:** fase 1 parcial (faltam o critério de sucesso do projeto como peça de portfólio, o inventário de recursos, o glossário, custos e benefícios, e a avaliação inicial de ferramentas e técnicas); fase 2 com 2.1 feita e 2.2, 2.3 e 2.4 parciais; fases 3 a 6 só com os nomes das tarefas oficiais.

<a id="d23"></a>
### D23. Critérios de sucesso do negócio (1.1) — 13/12/2026

**Decisão:** o projeto é considerado bem-sucedido, como peça de portfólio, se cumprir três critérios: (1) reprodutível, em dois níveis: a partir das variáveis publicadas, quem seguir o README refaz o modelo, a avaliação e os resultados; a partir das legendas, quem refizer a coleta chega às mesmas variáveis, desde que as legendas continuem iguais no YouTube; (2) honesto: o critério de aprovação e as decisões estão registrados com data anterior ao resultado, e o resultado é publicado como saiu; (3) compreensível: quem não conhece o programa entende a pergunta e o resultado só pelo README.

**Opções consideradas:** os três critérios acima, mais um quarto: "o modelo passa no teste estatístico".

**Por que sem o quarto:** o critério de negócio é diferente do técnico (o guia do CRISP-DM os separa). O teste estatístico já é o critério técnico da tarefa 1.3. Como critério de negócio, tornaria o projeto um fracasso mesmo com um trabalho bem feito e um resultado negativo honesto.

**Base:** o guia do CRISP-DM pede critérios mensuráveis quando possível, ligados a um objetivo, com indicação de quem julga os subjetivos. O critério "compreensível" é subjetivo, e o leitor que o julga ainda será definido.

**Limite e revisão:** as legendas completas não são publicadas, então o nível 2 da reprodutibilidade depende de refazer a coleta (`references/coleta.md`). A redação em dois níveis foi adotada no mesmo dia, a pedido da autora, depois de notar que o critério original prometia mais do que o projeto consegue entregar. Verificado em 13/12/2026 na ajuda oficial do YouTube: as legendas automáticas podem mudar, porque o YouTube diz melhorar continuamente o reconhecimento de fala e o criador pode editar a legenda (a edição gera uma nova faixa). Não foi encontrada fonte dizendo se legendas antigas são geradas de novo, e a mudança não foi testada nos vídeos do projeto. A data da extração das legendas usadas aqui (07/12/2026) está no próprio arquivo bruto.

<a id="d24"></a>
### D24. Prazo e escopo da versão 1 (1.2) — 13/12/2026

> **Substituída pela D30 (sem prazo por enquanto).**

**Decisão:** a autora quer terminar o projeto em até uma semana. A versão 1 será publicada até 20/12/2026, com as seis fases do guia completas, o teste nas temporadas 1 a 7 e a homologação na temporada 8 (episódios 1 a 6). A previsão ao vivo dos episódios seguintes da T8 fica como continuação, descrita no plano de monitoramento (tarefa 6.2).

**Opções consideradas:** (A) versão 1 sem a previsão ao vivo (escolhida); (B) esperar o fim da T8 para incluir a previsão ao vivo.

**Por que A:** a T8 tem 11 episódios mais a final ao vivo, um por semana, às terças. Em uma semana saem no máximo um ou dois episódios novos, o que não permite um teste ao vivo com sentido. A conta de que o episódio 11 sai por volta de 5 de janeiro é estimativa, não consta nas fontes.

**Calendário estimado (não é teste):** 14/12 fechar fases 1 e 2; 15 e 16/12 fase 3; 17 e 18/12 fase 4; 19/12 fase 5; 20/12 fase 6.

**Riscos:** o modelo pode não passar no teste estatístico com só 40 episódios (resultado negativo é publicado como saiu, ver D23); a fase 3 pode estourar o prazo; o direito de uso das legendas ainda não foi confirmado.

<a id="d25"></a>
### D25. Direito de uso das legendas (1.2) — 13/12/2026

**Decisão:** manter o plano e registrar o risco com transparência: nenhuma legenda completa vai para o GitHub; a coleta é documentada como foi feita (`references/coleta.md`); o README avisa que o texto original pertence ao canal e que o projeto publica só contagens, variáveis e resultados.

**Opções consideradas:** (A) manter e registrar o risco (escolhida); (B) pedir permissão escrita ao canal antes de publicar; (C) publicar só código e resultados, sem as tabelas derivadas das legendas.

**Por que A:** não atrasa o prazo da versão 1 (D24) e mantém a reprodutibilidade no nível das variáveis (D23). B pode demorar mais que a semana; C perde parte da reprodutibilidade.

**Base e limites:** os Termos de Serviço do YouTube (versão em inglês, lida em trechos nos resultados de busca; a página oficial não pôde ser aberta) proíbem acessar o serviço por meios automatizados e reproduzir ou usar o conteúdo sem autorização ou permissão escrita. Não foi verificado se a coleta do projeto (via navegador) conta como automatizada, e isto não é parecer jurídico. O risco não desaparece; fica explícito. A permissão do canal (opção B) continua possível a qualquer momento.

<a id="d26"></a>
### D26. Ordem de trabalho: primeiro uma linha simples de ponta a ponta (1.4) — 13/12/2026

> **Substituída pela D30.**

**Decisão:** o trabalho segue a ordem usada na prática, e as tarefas do guia do CRISP-DM ficam como etiquetas de documentação. Seis passos: (1) problema e métrica; (2) dados; (3) teste de sinal mais simples: a candidata mais citada no episódio é quem sai? (sem modelo, nos 17 episódios já conferidos; exploratório, não conta para o critério de aprovação); (4) primeira linha completa, com menções cruas, modelo simples, escore de Brier e teste de permutação; (5) melhorar: dicionário de nomes, desempenho anunciado na fala e histórico, decididos antes de olhar o resultado; (6) avaliar e entregar: homologação na T8, relatório e README, com os fracassos incluídos. As lacunas das tarefas 1.2 e 1.4 do guia viram documentação a completar, sem travar os passos seguintes.

**Opções consideradas:** (A) manter uma fase inteira por vez, como estava; (B) a ordem acima (escolhida).

**Por que B:** a prática recomendada é começar por métrica e primeiro modelo simples, com o fluxo de dados correto, e só depois sofisticar (Rules of Machine Learning, do Google; ver references/referencias.md, R9). No plano anterior, a fase 3 inteira vinha antes de qualquer modelo, e só no fim se saberia se a fala tem sinal. O guia do CRISP-DM diz que a sequência das fases não é rígida (R1).

**Limites:** o guia do Google foi escrito para sistemas de empresa, não para um projeto pessoal; foi lido por trechos, não por inteiro. A ordem proposta é uma adaptação nossa e não foi testada. Atenção: variáveis escolhidas olhando o resultado das T1 a T7 invalidariam o teste de permutação; por isso o passo 5 exige decidir antes de olhar.


<a id="d27"></a>
### D27. Uma especificação curta por tarefa, ligada ao quadro (transversal) — 13/12/2026

> **Substituída pela D30 (as fichas foram apagadas).**

**Decisão:** cada cartão do quadro tem um arquivo de especificação em `docs/tarefas/`, a partir de `_modelo.md`: objetivo, "pronto quando" conferível, entradas, saídas, de quem depende, o que alimenta, decisões ligadas e resultado. O quadro traz só o mínimo e aponta para o arquivo. Os arquivos se citam entre si por link direto nos dois sentidos. Limite: cerca de 230 palavras por arquivo (escolha nossa, sem fonte; limitar por linhas não funcionava, porque as linhas podiam ser longas), só os campos do modelo, incluindo "Fora do escopo"; o arquivo só cresce ao preencher o resultado e ao acrescentar links de decisões. Não há conferência automática: a conferência é manual, antes de marcar a tarefa como pronta. A especificação de um cartão é criada quando ele entra em Próximo, não antes (hoje existem 3). Nome do arquivo: fase, número da primeira tarefa do guia que o cartão cobre e assunto (`2_3_teste_de_sinal.md`).

**Publicação:** as especificações vão para o GitHub com o resto do repositório (a autora escolheu publicar, em vez de mantê-las só no computador); o README explica que são documentação de trabalho. Um script de conferência chegou a ser criado e foi apagado no mesmo dia, a pedido da autora: estava fora do guia do CRISP-DM, só conferia a forma (campos, tamanho, links) e nada garantia que alguém o rodasse. Regra da autora: nada fora do guia deve ser criado.

**Opções consideradas:** (A) um arquivo por tarefa (escolhida pela autora); (B) um documento único com uma seção por tarefa (minha recomendação inicial).

**Por que A:** a autora preferiu links diretos e rastro claro entre os arquivos. O custo é ter até 24 arquivos; criá-los só quando o cartão entra em Próximo evita documentos que ninguém lê.

**Base e limites:** combina práticas verificadas em busca: documentação junto do código no mesmo repositório ("docs as code", Write the Docs), critérios de aceitação por item como "definição de pronto" (Atlassian) e a ideia de documentação viva (Martraire), com o aviso de que "viva" sem regra de atualização vira documento parado. Não encontrei fonte para o limite de tamanho nem para o crescimento controlado: são desenho nosso, sem teste. O "pronto quando" aponta para algo que existe ou roda, porque uma lista marcada não prova que o trabalho foi feito. Links para o GitHub só funcionam depois da publicação, que exige autorização da autora.


<a id="d28"></a>
### D28. Estrutura e escopo do repositório (transversal) — 13/12/2026

**Decisão:** o repositório segue o modelo mais usado em ciência de dados (Cookiecutter Data Science), adaptado ao CRISP-DM. O que já existia não limita a estrutura: o que não couber é movido, refeito ou apagado. **Estado: definida; a primeira parte da migração foi feita em 13/12/2026** (ver "Migração").

**Estrutura-alvo**

| Caminho | O que contém |
|---|---|
| `README.md`, `LICENSE`, `requirements.txt`, `.gitignore` | vitrine, licença, ambiente com versões fixas, o que não vai ao GitHub |
| `data/raw/` | dados originais, nunca editados (legendas completas fora do GitHub) |
| `data/interim/` | tabelas intermediárias geradas por código (contagens, amostras, descrições) |
| `data/processed/` | tabelas finais que entram no modelo, geradas por código |
| `previsao_cdb/` | todo o código reutilizável (hoje `src/`); notebooks só chamam funções daqui |
| `notebooks/` | um por fase que precisa de código: `<fase>_<assunto>.ipynb`, com texto e saídas salvas |
| `docs/` | `01_entendimento_do_negocio.md`, `decisoes.md` e `tarefas/` (uma ficha por tarefa, D27) |
| `references/` | origem dos dados (`coleta.md`) e fontes consultadas (`referencias.md`) |
| `reports/` | só os entregáveis da fase 6 (relatório final e figuras); criada quando existir o primeiro |
| `coleta/` | script de extração das legendas (JavaScript; fica à parte do módulo Python) |
| `models/` | só se houver modelo treinado salvo (fase 4); não criar antes |

**Regras de escopo**
1. Todo arquivo é (a) produto de uma tarefa do guia do CRISP-DM, (b) código usado por um notebook, (c) dado, ou (d) apoio listado na tabela acima. Não cabe em nenhum: não entra.
2. Dado bruto não se edita; toda tabela de `interim/` e `processed/` nasce de código e se refaz rodando de novo (CSV com ";" e UTF-8 com BOM).
3. Lógica que se repete ou que o notebook precisa de novo vai para `previsao_cdb/`; o notebook explica e chama.
4. Nome de tabela intermediária: `<nº da tarefa>_<assunto>.csv` (ex.: `2_4_mencoes_por_participante_episodio.csv`).
5. Pasta nova só com decisão registrada aqui; pasta vazia não existe.
6. Mudou a estrutura: atualizar a tabela do README e esta decisão no mesmo dia.

**Migração (feita em 13/12/2026: a primeira, a segunda e a terceira linhas; o restante fica para as tarefas indicadas)**
- `src/` → `previsao_cdb/`; trocar os imports do notebook 02.
- `reports/2_*.csv` (4 tabelas) → `data/interim/`.
- `docs/coleta.md` e `docs/referencias.md` → `references/`.
- `docs/revisao_do_plano.md`: seus 4 pontos viram cartões no quadro e o arquivo é apagado.
- A contagem de menções, hoje dentro do notebook 02, vai para `previsao_cdb/` na 3.1.
- Teste de que nada quebrou: antes de mover, commit local de segurança (com autorização); depois, regerar as 4 tabelas de `data/processed/`, comparar com as atuais e rodar o notebook 02 do início ao fim.

**Opções consideradas:** (A) manter a estrutura que já existia e só escrever regras (minha primeira proposta); (B) adotar o modelo de mercado adaptado, mesmo com refatoração (escolhida pela autora); (C) uma pasta por fase do CRISP-DM, como em alguns modelos de exemplo.

**Por que B:** é o formato que quem avalia um portfólio reconhece. C duplica pastas e separa tabelas que o código lê juntas.

**Base e limites:** Cookiecutter Data Science, páginas oficiais (home e "opinions"), lidas por inteiro: dados brutos imutáveis, divisão raw/interim/processed, referências, relatórios, módulo de código e notebooks para explorar e comunicar. Modelos de CRISP-DM em repositórios são livres; só vi trechos. **Escolhas nossas, sem fonte:** `references/` receber `coleta.md` e `referencias.md`; a regra de nome das tabelas; a regra 1. **Não adotados por ora:** `Makefile` (Windows), `pyproject.toml` (só preciso se o módulo for instalado; hoje roda com `python -m` na raiz), iniciais do autor no nome do notebook (projeto de uma pessoa). Não testei a migração.


<a id="d29"></a>
### D29. Sistema de trabalho com IA e recuperação de contexto (transversal) — 13/12/2026

**Decisão:** o trabalho com o Claude segue três camadas de leitura no começo de cada conversa, sem arquivo novo: (1) mapa e regras de escopo, no README; (2) estado das 24 tarefas, próximo passo e caminho crítico, em `docs/01_entendimento_do_negocio.md`, seção "Estado do projeto"; (3) lista das decisões em vigor, no topo deste arquivo. Depois se lê só a ficha da tarefa do dia. Os documentos têm cabeçalho de quatro linhas (papel, escopo, tarefa do guia, atualização). Papéis: o Claude executa, explica, valida e atualiza a documentação; a autora decide. Toda manhã o Claude propõe uma única meta do dia, com o produto que prova que ela acabou. Ao fim de cada fase, um agente independente, só de leitura, revisa o repositório (é a revisão do processo da tarefa 5.2 do guia). Se o estado e as instruções do projeto divergirem, valem os arquivos.

**Opções consideradas:** (A) este sistema, sem arquivos novos (escolhida); (B) um arquivo de contexto novo na raiz (`CLAUDE.md`), recusado por contrariar a regra de não criar o que está fora do guia; (C) depender só das instruções do projeto, sem estado nos arquivos.

**Por que A:** reaproveita documentos que já existem e mantém uma fonte única para cada tipo de informação. Em 13/12/2026 um agente independente leu o repositório inteiro em cerca de seis minutos e achou o erro do critério de aprovação, o que mostra o valor da revisão externa.

**Base e limites:** desenho nosso, sem fonte e sem teste: o cabeçalho, o limite de tamanho e a ordem de leitura. A primeira conversa nova mostrará se a leitura inicial basta. As instruções do projeto só a autora edita; o texto sugerido para elas foi entregue no chat.


<a id="d30"></a>
### D30. Recomeço das fases, novo foco e um texto por fase (transversal) — 13/12/2026

**Decisão:** recomeçar as fases mantendo os dados coletados.

- **Pergunta:** só pelo que se falou até ali, qual é a chance de cada uma sair? E esse palpite é melhor do que dividir por igual?
- **Leitor:** alguém curioso, talvez conheça o programa, sem conhecimento de dados.
- **Frase que o leitor deve pensar:** ela conduz um projeto do começo ao fim, transforma texto falado em previsão e sabe dizer quanto dá para confiar nela.
- **Critério:** erro menor que o do palpite por igual e chance menor que 1 em 20 de ser sorte.
- **Documentos:** um por fase em `docs/`, com as tarefas do guia como títulos, sem citar o método; o plano fica na fase 1; só a próxima fase é detalhada. As fichas, o plano separado e a revisão do plano foram apagados (seguem no histórico).
- **Prazo:** deixado de lado por enquanto.

**Por que:** a autora quis uma versão que um leitor de fora consiga ler, decidida passo a passo.

**Limite:** com cerca de 40 episódios, "não deu para provar" é um resultado possível.

---

<a id="d31"></a>
### D31. Quem julga se o projeto é compreensível (1.1) — 13/12/2026

**Decisão:** uma pessoa que conheça o programa, mas não entenda de dados, lê o texto e conta com as palavras dela a pergunta e a resposta.

**Opções consideradas:** essa leitora; a própria Jé.

**Motivo:** quem escreveu já sabe o que o texto quis dizer. Completa a decisão 23, que deixava o leitor por definir.

---

<a id="d32"></a>
### D32. Quando a fala não diz quem está no Flop (1.2) — 13/12/2026

**Decisão:** todas que ainda estão na competição, pelo que se falou até ali (nunca pela wiki), viram candidatas; o episódio continua na avaliação.

**Opções consideradas:** essa regra; tirar o episódio da avaliação e informar quantos saíram.

**Motivo:** há poucos episódios para perder, e o palpite por igual se divide entre as mesmas candidatas, então a comparação continua justa. Não se sabe ainda em quantos episódios isso acontece.

---

<a id="d33"></a>
### D33. Episódios em que ninguém sai (1.2) — 13/12/2026

**Decisão:** não recebem nota; a fala deles continua valendo para os palpites seguintes; o resultado lista quais foram.

**Opções consideradas:** essa regra; contar o episódio com todas as candidatas como "não saiu".

**Motivo:** não há eliminada para comparar. Pela tabela atual, são 6 nas temporadas 1 a 7 (um é repescagem, três não tiveram Flop, dois tiveram Flop e ninguém saiu), contagem da wiki ainda sem conferir na fala. Limite: ao vivo, o palpite seria dado sem saber que ninguém sairia.

---

<a id="d34"></a>
### D34. Episódio em que saem duas (1.2) — 13/12/2026

**Decisão:** recebe nota, com as duas contando como eliminadas.

**Opções consideradas:** essa regra; deixar o episódio fora da nota.

**Motivo:** há resposta para comparar. É um caso só nas temporadas 1 a 7 (pela wiki). *Correção de 13/12/2026, ao descrever os dados: esse caso (T6 ep. 5) é um vídeo que revela quem saiu, então fica sem nota; hoje a regra não se aplica a nenhum episódio avaliado.* Limite: as porcentagens somam 100%, então o modelo não consegue apostar tudo nas duas. O código da nota (`previsao_cdb/avaliacao.py`) só aceita uma eliminada por episódio e precisa ser ajustado na modelagem.

---

<a id="d35"></a>
### D35. Desistência (1.2) — 13/12/2026

**Decisão:** não conta como eliminação. Se for a única saída do episódio, ele não recebe nota; depois, a participante deixa de ser candidata.

**Opções consideradas:** essa regra; contar como saída comum.

**Motivo:** o projeto prevê a escolha dos jurados, e a fala não indicaria uma decisão pessoal. Há um caso nos dados da wiki.

---

<a id="d36"></a>
### D36. Finais (1.1) — 13/12/2026

**Decisão:** as finais não são previstas. Prever a vencedora pode ser uma extensão futura.

**Opções consideradas:** essa regra; prever também a vencedora.

**Motivo:** o projeto trata de quem sai, não de quem vence; seria outra pergunta, com só 7 finais nas temporadas 1 a 7 para aprender.

---

<a id="d37"></a>
### D37. Recomeço do entendimento dos dados e um notebook por tarefa (fase 2) — 13/12/2026

**Decisão:** a fase recomeça do zero, mantendo a coleta e os dados brutos. Um notebook por tarefa (`02a_descricao`, `02b_qualidade`, `02c_exploracao`), criado quando a tarefa for feita; as conclusões ficam em `docs/02_entendimento_dos_dados.md`; a qualidade vem antes da exploração. As tabelas intermediárias passam a se chamar `<tarefa>_<assunto>.csv`.

**Opções consideradas:** essa organização; um notebook só, recomeçado em branco.

**Motivo:** o notebook anterior misturava descrição, conferência, qualidade, exploração e critério de sucesso. A qualidade antes, porque contar citações depende de os nomes estarem certos.

---

<a id="d38"></a>
### D38. Contagem de candidatas na descrição dos dados (2.2) — 13/12/2026

**Decisão:** na descrição, o número de candidatas por episódio é contado pela wiki, marcado como provisório. Não entra no palpite, que usa só a fala.

**Opções consideradas:** contar pela wiki; ler as legendas episódio por episódio.

**Motivo:** ler é mais fiel, mas demora bem mais, e só 17 episódios foram lidos. Limite: o número pode mudar quando a fala for olhada.

---

<a id="d39"></a>
### D39. Pistas a procurar na fala (2.3) — 14/12/2026

**Decisão:** quatro pistas: como foi no episódio; como vinha indo; quanta atenção recebeu; quanto movimenta o programa (humor, carisma, conflitos, bordões). Hipótese de Jé para a quarta: quem movimenta mais sai menos. Amplia a decisão 16.

**Opções consideradas:** a quarta pista só com carisma e humor; separar em duas; deixar para depois.

**Motivo:** movimentar o programa vai além de ser engraçada, e juntar evita multiplicar pistas com poucos episódios. **Limites:** é a mais difícil de medir (a lista de palavras precisa ser escrita antes) e pode se confundir com a atenção. A hipótese vem de quem assistiu e já conhece os resultados; o teste mais limpo é a temporada 8 e o ao vivo.

<a id="d40"></a>
### D40. Como coletar episódios novos (2.1) — 14/12/2026

**Decisão:** manual: o programa lê um vídeo por vez no navegador, outro gera o arquivo, e os episódios novos ficam em arquivos separados em `data/raw/`. A coleta original não é alterada.

**Opções consideradas:** (A) manual (escolhida); (B) robô em Python que abre os vídeos sozinho; (C) uma skill ou agente.

**Motivo:** os 68 vídeos já estão coletados, então o trabalho manual é só o de cada episódio novo. O robô seria claramente acesso automatizado ao YouTube, o que aumenta o risco da decisão 25. C dependeria de IA para repetir. **Limites:** refazer a coleta inteira seria trabalhoso; se o YouTube mudar a página, o programa precisa ser ajustado.

<a id="d41"></a>
### D41. Como conferir e corrigir os nomes (2.4) — 14/12/2026

**Decisão:** medir o acerto de nomes comparando, no mesmo vídeo, a legenda feita por pessoas com a automática; corrigir com uma lista de grafias por participante, montada na preparação com a regra da decisão 9 (os trechos são lidos pelo Claude).

**Opções consideradas:** Jé assistir a trechos sorteados (descartada: ela não fará trabalho manual); só sinais automáticos, sem referência.

**Motivo:** usa vídeos inteiros e não depende de ouvir. Procurando só o nome certo, a automática acerta 209 de 394 citações; com as grafias dela, 342. **Limites:** quatro vídeos, das temporadas 3 e 4; grafias escolhidas depois de ver os erros; os trechos serão lidos, não ouvidos.

<a id="d42"></a>
### D42. Base de modelagem anterior ao recomeço (2.4) — 14/12/2026

**Decisão:** apagar o código e a tabela de modelagem feitos antes do recomeço.

**Opções consideradas:** manter com um aviso até a preparação.

**Motivo:** usavam a wiki como informação para a previsão, e o modelo só pode ouvir a transcrição. A versão antiga fica no histórico do Git.

<a id="d43"></a>
### D43. Como nomear os arquivos (transversal) — 14/12/2026

**Decisão:** tabela intermediária: tarefa e assunto; notebook: número da fase, letra e tarefa; código em Python: o assunto; programa de navegador: ação, coisa e lugar. Três programas de `coleta/` foram renomeados.

**Opções consideradas:** dar ao código o nome da tarefa; deixar os programas sem regra.

**Motivo:** o nome da tarefa diz quando o código foi usado, não o que faz, e o código pode servir a várias tarefas. Não há padrão único no mercado; a regra segue o que o projeto já fazia, perto do modelo Cookiecutter Data Science, e fica escrita. **Limites:** a regra para programas de navegador é escolha do projeto.

<a id="d44"></a>
### D44. O que está fora das regras do repositório (transversal) — 14/12/2026

**Decisão:** apagar `previsao_cdb/avaliacao.py` e `data/interim/2_3_conferencia_flop_amostra.csv`. Na exploração, quem estava no Flop vem da wiki, nos 43 episódios com nota.

**Opções consideradas:** manter os dois como exceções anotadas.

**Motivo:** nada usava o código, que estava incompleto; a regra de aprovação está escrita no documento da fase 1. A tabela foi preenchida à mão e cobria 17 episódios. **Limites:** a exploração passa a usar o gabarito para escolher as candidatas, o que o palpite não pode fazer; o resultado dela não mede o modelo. Os dois arquivos continuam no histórico do Git.

<a id="d45"></a>
### D45. O que a exploração responde (2.3) — 14/12/2026

**Decisão:** a exploração verifica se dá para contar quantas vezes cada candidata é citada, sem olhar quem saiu. A comparação com quem saiu fica para depois da lista de nomes.

**Opções consideradas:** comparar já "a mais citada é quem sai?" e marcar como preliminar.

**Motivo:** hoje só há o primeiro nome e poucas grafias; uma candidata com poucas citações pode ser só um nome mal escrito pela legenda, e o resultado enganaria. **Limites:** a fase 2 termina sem nenhum indício de que a fala ajuda a prever.

<a id="d46"></a>
### D46. A prévia do próximo episódio fica na fala (2.4, confirma D19) — 14/12/2026

**Decisão:** manter a prévia que o vídeo mostra no fim como parte da fala do episódio.

**Opções consideradas:** cortar tudo depois da chamada do próximo episódio (recomendação do assistente).

**Motivo:** escolha da autora. Nos vídeos que recebem nota, a busca não achou nome de candidata na prévia (notebook de qualidade). A contagem de citações passou a incluí-la; os totais de casos sem citação e com menos de 3 não mudaram. **Limites:** a prévia traz cenas do episódio seguinte e pode mostrar, sem dizer o nome, quem continua.

**Depois (15/12/2026):** a segunda tentativa do modelo retira a prévia ([decisão 50](#d50)). Tirá-la também da primeira não muda o resultado dela (0,633, valor p 0,32).

<a id="d47"></a>
### D47. A wiki como lista de nomes do elenco (1.3) — 14/12/2026

**Decisão:** o palpite pode usar da wiki os nomes de quem participa de cada temporada, para saber quem procurar na fala. Quem está no Flop, o desempenho e quem saiu continuam fora.

**Opções consideradas:** tirar os nomes da própria fala, das apresentações no primeiro episódio.

**Motivo:** o elenco é conhecido antes do resultado e não diz quem saiu; tirar os nomes da legenda automática erraria mais. **Limites:** é uma exceção à regra de que o modelo só ouve a fala; quem usava outro nome na época pode não ser encontrada só com essa lista; a lista da wiki é a da temporada inteira, e quem entrou no meio não era conhecido no começo.

<a id="d48"></a>
### D48. Quem lê o Flop na fala (fase 3) — 14/12/2026

**Decisão:** um assistente de IA lê a fala de um episódio por vez, com o elenco da temporada, e diz quem foi para o Flop. **Condição, fixada antes de ler os 26 episódios que faltavam:** incluir todas as do Flop em pelo menos 36 dos 40 episódios com Flop (o programa de frases consegue 29). Se passar, vale também na temporada 8 e ao vivo.

**Testes antes de decidir:** em 17 episódios (11 em que o programa errava e 6 sorteados), 14 com Flop, incluiu todas nos 14; perguntado sem a fala, disse não saber nenhum dos 17; com os nomes do elenco trocados na fala, a resposta acompanhou a troca em 8 de 8.

**Opções consideradas:** o programa de frases de anúncio, que qualquer pessoa repete igual, mas erra mais.

**Limites:** episódios novos dependem de um assistente de IA; rodar de novo pode mudar respostas; os testes não provam que o modelo não conhece o programa.

**Sem Flop (14/12):** quando a leitura vem vazia, um segundo pedido pergunta quem ainda compete (aplica a decisão 32). Na T6 ep. 9 e na T7 ep. 7 a resposta foi igual à wiki.

**Resultado (14/12):** nos 43 episódios, incluiu todas as do Flop em 40 de 40, com lista igual à da wiki em 36; quem saiu está na lista em 41, e nos outros 2 (semifinais sem Flop) a lista veio vazia. **Adotado.** Roteiro em `references/roteiro_leitor_flop.md`, respostas em `references/flop_leitor.csv`, testes em `references/flop_leitor_testes.json`.

<a id="d49"></a>
### D49. Primeira tentativa de modelo (fase 4) — 14/12/2026

**Decisão, registrada antes de qualquer resultado:** testar primeiro só com as pistas que o programa já calcula ou que saem das respostas do Flop: fatia das citações no episódio, fatia média nos episódios anteriores e vezes no Flop antes. O modelo é uma regressão logística por episódio (as chances das candidatas somam 100%), com uma contenção fixa (ridge = 1) para não exagerar com poucos dados. Pista sem dado vale a média das candidatas do episódio. O teste é o já decidido: uma temporada de fora por vez (D14), Brier contra o palpite por igual e teste de permutação (D21), sorteando 100 mil vezes quem sai em cada episódio.

**Opção considerada:** ler antes o desempenho e a avaliação dos jurados em todos os episódios, mais caro.

**Limite:** se o resultado for fraco e forem acrescentadas pistas, o novo teste usa os mesmos episódios e tende a parecer melhor do que é; todas as tentativas ficam registradas e a temporada 8 continua guardada.

**Resultado (14/12/2026):** reprovado. Erro 0,633 contra 0,622 do palpite por igual, valor p 0,32, nos 43 episódios.

<a id="d50"></a>
### D50. Pistas da segunda tentativa (fase 4) — 14/12/2026

**Decisão, registrada antes de ler os episódios:** avaliar cinco pistas: (1) fatia das citações no episódio, (2) fatia média nos episódios anteriores, (3) vezes no Flop antes, (4) entrega da prova do Flop segundo os jurados, com erro de briefing quando for dito, e (5) o que os jurados disseram dela na prova principal. Quem é anunciada salva no próprio episódio fica fora da conta, tanto no modelo quanto no palpite por igual. A prévia do episódio seguinte sai da entrada.

**Reserva, não entram agora:** como ela foi parar no Flop, a trajetória nos episódios anteriores e os conflitos.

**Motivo:** com 43 episódios, cada pista a mais aumenta o risco de o modelo se ajustar a coincidências.

**Limite:** é a segunda tentativa nos mesmos episódios, então um resultado bom tende a parecer melhor do que é.

**Como as notas são lidas (acrescentado em 15/12/2026, antes da leitura):** notas de -2 a +2 pelo [roteiro](../references/roteiro_leitor_notas.md); erro de briefing vale -2. **Condição do teste:** em cinco episódios de temporadas diferentes, duas leituras separadas precisam dar a mesma resposta em pelo menos 80% das anotações (duas notas e salva ou não, por candidata). O kappa de Cohen é mostrado junto, como alerta.

**Resultado do teste (15/12/2026):** passou, com 40 de 45 anotações iguais (89%) nos episódios T2 e2, T3 e2, T4 e3, T5 e2 e T6 e1 ([respostas](../references/notas_leitor_teste.json)). Kappa ponderado: 0,80 na entrega do Flop e 0,72 na prova principal; salva ou não, 15 de 15. Problema encontrado: as notas quase sempre empatam entre as candidatas do mesmo episódio. Na T4 e3 não há comentário dos jurados sobre a entrega antes do corte.

**Teste de desempate (15/12/2026, regra fixada antes da leitura):** contagem de críticas e elogios contra comparação direta, nos mesmos cinco episódios. A unidade é o par de candidatas não salvas ("quem foi mais criticada, ou empate"), na prova principal e na entrega. Fica o método em que duas leituras derem a mesma resposta em pelo menos 80% dos pares e que separar mais pares. Os dois leitores aplicam os dois métodos na mesma leitura, então os métodos não são independentes entre si.

**Resultado do desempate:** ficou a **contagem** (saldo de elogios menos críticas): 12 de 14 pares iguais (86%) e 7 separados nas duas leituras. A comparação direta não passou: 11 de 14 (79%), com 4 separados. Na entrega do Flop a contagem separou só 2 de 7 pares ([respostas](../references/desempate_teste.json)).

**Regra do erro de briefing (15/12/2026, substitui o -2):** quem descumpre o pedido conta como a mais criticada naquela prova, na principal ou na entrega do Flop, mesmo com saldo melhor. Se duas descumprirem, empatam. A pergunta não passou pelo teste de desempate; no teste das notas, só uma de duas leituras marcou o único caso. Ter ido direto para o Flop fica na reserva, em "como ela foi parar no Flop", como primeira da fila.

**Definição de erro de briefing (15/12/2026, antes de qualquer resultado):** a primeira pergunta marcou 40 de 97 candidatas na prova principal, sinal de que estava vaga. Passa a valer a definição com exemplos do [roteiro](../references/roteiro_leitor_notas.md). As duas leituras de teste estão em [briefing_teste.json](../references/briefing_teste.json). **Condição:** em cinco episódios com marcação, duas leituras concordam em pelo menos 80% das respostas e, entre as marcadas por alguma, metade ou mais é marcada pelas duas. Se passar, os demais episódios com marcação são relidos; se não, a regra vale só na entrega do Flop.

**Resultado (15/12/2026):** passou. As duas leituras concordaram nas 26 respostas dos cinco episódios de teste, e as 8 marcadas por uma foram marcadas pela outra. Os outros 20 episódios com marcação foram relidos uma vez, sem rodar o modelo antes. Entre as 97 candidatas não salvas, o erro de briefing na prova principal caiu de 40 para 33 marcadas e, na entrega do Flop, foi de 6 para 8. Limite: a concordância vem de cinco episódios, e os leitores são o mesmo modelo, então mede se a pergunta é clara, não se a resposta está certa.

**Resultado da segunda tentativa (15/12/2026):** reprovada. Erro 0,613 contra 0,528 do palpite por igual, valor p 0,57, nos 43 episódios e 97 candidatas não salvas. Antes de rodar, cinco casos de salva em dúvida foram relidos e bateram com o anotado, e nenhum eliminado estava marcado como salvo. O erro não se compara com o da primeira tentativa, porque o palpite por igual agora tira as salvas. Visto depois do resultado, e sem valer como critério: a maior chance caiu em quem saiu em 26 episódios, contra 20 esperados num chute.

**Decisão da Jé (15/12/2026):** parar de acrescentar pistas e seguir para a avaliação. As pistas de reserva não serão testadas na versão 1: nos mesmos episódios, um bom resultado poderia ser só sorte. A temporada 8 continua sem uso.
