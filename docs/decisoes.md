# Registro de decisões

Cada decisão do projeto, na ordem em que foi tomada, com as opções consideradas e o motivo da escolha. O número entre parênteses é a tarefa do plano CRISP-DM em que a decisão aconteceu.

Registrar as decisões **antes** de ver o resultado final serve para mostrar que as escolhas não foram ajustadas para favorecer o resultado.

---

### D1. Objetivo do projeto (1.1) — 07/12/2026

**Decisão:** avaliar em que medida o conteúdo falado nos episódios contém informação preditiva sobre a eliminação de participantes, além do desempenho nas provas.

**Por quê:** o desempenho nas provas (quem foi para o Flop, histórico de vitórias) já prevê boa parte das eliminações. A pergunta interessante é se a fala acrescenta algo a isso, e não apenas se é possível prever.

### D2. Critério de sucesso (1.2) — 07/12/2026

**Decisão:** a fala só "ajuda" se:

1. o modelo com fala acertar mais que o modelo sem fala em **pelo menos 6 das 8 temporadas**; e
2. a melhora, comparada episódio a episódio, se mantiver ao **reamostrar os episódios milhares de vezes** (*bootstrap*: sortear episódios com reposição e recalcular a diferença, para ver se ela continua acima de zero em ao menos 95% dos sorteios).

Os episódios 1 a 3 de cada temporada, quando ainda quase não há histórico, são analisados à parte, de forma descritiva.

**Opções consideradas:** (A) qualquer melhora na taxa de acerto geral; (B) melhora estatisticamente significativa só no geral; (C) a combinação acima.

**Por quê C:** com cerca de 53 episódios avaliados, um único acerto a mais muda a taxa em cerca de 2 pontos percentuais. Uma melhora "no geral" pode vir de uma temporada só. Exigir consistência entre temporadas e estabilidade no bootstrap protege contra conclusões tiradas do acaso.

### D3. Semifinais sem Flop (1.3) — 07/12/2026

**Decisão:** entram na avaliação, marcadas como "episódio sem Flop" e avaliadas também à parte.

**Por quê:** são eliminações reais, mas com outra dinâmica (sem prova de Flop). Misturá-las sem marcação distorceria a comparação.

### D4. Repescagem (1.3) — 07/12/2026

**Decisão:** o episódio de repescagem **não** é um alvo de previsão. Mas a fala dele é usada para os episódios seguintes, e quem volta mantém o histórico acumulado, com uma marca "voltou".

**Opções consideradas:** excluir a repescagem por completo; incluí-la como um episódio normal.

**Por quê:** ninguém é eliminado por Flop na repescagem, então não há o que prever ali. Mas o que se fala nela (quem volta, como volta) pode influenciar os episódios seguintes.

### D5. Convenção do episódio de saída (2.2) — 07/12/2026

**Decisão:** a eliminação pertence ao episódio em que a participante **perdeu o Flop**, e não ao episódio em que a saída foi anunciada (que é o seguinte).

**Por quê:** é o que a wiki usa, e evita vazamento: o anúncio acontece no começo do episódio seguinte, depois do momento em que a previsão é feita.

### D6. A wiki é o gabarito (2.2) — 07/12/2026

**Decisão:** a tabela da wiki é o gabarito de quem saiu em cada episódio.

**Evidência:** nos 4 casos em que um rascunho anterior discordava da wiki (T1 Mariana, T3 Paloma Barbiezinha, T8 Aysha, T8 eps. 5–6), a legenda confirmou a wiki. Ver notebook 02, seção 2.2.

### D7. Escopo da T8 (1.3, revista na 2.2) — 07/12/2026

**Decisão:** a temporada 8, em exibição, é avaliada até o ep. 6. Os episódios seguintes ficam para a previsão ao vivo (tarefa opcional 6.4), que começa quando o ep. 7 (repescagem) for ao ar.

**Por quê:** a análise principal não depende do ep. 7 (ver D4), então não há motivo para esperar por ele.

### D8. Nome da participante Mhanuela com H (2.2) — 07/12/2026

**Decisão:** separar dois usos do nome.

- **Na busca nas legendas (modelo):** vale o nome usado **na época do programa**, porque é o que aparece na fala. Ele entra como variação no dicionário de nomes (3.1).
- **Na identificação e nos relatórios:** a participante é identificada pelo nome atual, **Mhanuela com H**, como na wiki, e é assim que aparece em tabelas, gráficos e textos.

### D9. Dicionário de nomes: regra para grafias e apelidos (2.3 → 3.1) — 07/12/2026

**Decisão:** o dicionário inclui, além do nome oficial, apelidos e grafias da legenda. Uma variação entra se **pelo menos 8 de 10 ocorrências sorteadas** forem de fato a participante. Quando não houver forma confiável (caso da Ella, escrita igual ao pronome "ela"), as variáveis de fala dela ficam como **"sem dado"**, e não zero. A lista final é validada pela autora.

**Opções consideradas:** só o nome oficial; incluir todas as grafias parecidas sem checar.

**Por quê:** só com o nome oficial, 44% das participantes em jogo ficam sem nenhuma menção num episódio, e de forma desigual: somem justamente as de nome estilizado. Incluir variações sem checar troca o problema por menções falsas ("ela", "well"). Zero diria ao modelo "ninguém falou dela", o que seria falso; "sem dado" é a informação honesta. Ver notebook 02, seção 2.3.

### D10. Não usar a informação de quem fala (2.3) — 07/12/2026

**Decisão:** as variáveis de fala não vão depender de saber quem está falando (jurada, apresentador ou participante).

**Por quê:** só as temporadas 3 e 4 marcam quem fala. O critério de sucesso (D2) exige ganhar em pelo menos 6 das 8 temporadas, então variáveis que só existem em 2 delas não serviriam ao objetivo.

### D11. Organização do código (transversal) — 07/12/2026

**Decisão:** um notebook por fase do CRISP-DM em `notebooks/`, que conta a análise com texto e resultados, e a lógica reutilizável em `src/`. Nenhuma análise fica fora do repositório. As decisões ficam neste arquivo.

**Opções consideradas:** só scripts `.py`, sem notebooks.

**Por quê:** os notebooks mostram o raciocínio e os resultados lado a lado, que é o que quem avalia o portfólio lê; o `src/` evita duplicar código entre notebooks e scripts.

### D12. Dados que não vão para o GitHub (1.4) — 07/12/2026

**Decisão:** as legendas completas não são publicadas, porque são conteúdo do canal. A wiki de fãs é citada com crédito, conforme sua licença (CC BY-SA). Os notebooks mostram só trechos curtos das legendas, como evidência.
