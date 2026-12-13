# Revisão do plano e das decisões — 13/12/2026

Releitura das 25 decisões e do plano, para ver o que se sustenta, em quê, e o que merece dúvida. Nada foi mudado nas decisões: cada mudança só entra com a escolha da autora, uma por vez. Fontes citadas (R1 a R8) estão em `docs/referencias.md`.

**Legenda do apoio:** *dados* = testado ou conferido nos dados do projeto; *fonte* = apoiado em referência verificada; *escolha* = decisão razoável sem teste nem fonte.

## Decisões

| Decisão (assunto) | Apoio | Avaliação |
|---|---|---|
| D1 e D2 (objetivo e critério iniciais) | — | Substituídas por D13 e D14. Sem ação |
| D3 (semifinais sem Flop entram, marcadas) e D20 (saem as que revelam a final) | dados | Se sustenta |
| D4 (repescagem não é alvo, mas sua fala conta) | escolha | Razoável, baixo impacto |
| D5 (a eliminação pertence ao episódio do Flop) | dados | Se sustenta: é o que a wiki usa e evita vazamento |
| D6 (a wiki é o gabarito) | dados parciais | Conferida em 4 casos de discordância e numa amostra de 17 episódios; **o gabarito inteiro (706 linhas) não foi conferido** |
| D7 (T8: eps. 1 a 6 entram) | dados | Se sustenta |
| D8 (nome com H para identificar; nome da época para buscar) | dados | Se sustenta |
| D9 (nomes: variação entra com 8 de 10 ocorrências corretas) | escolha | **Frágil.** Com 10 ocorrências, 8 acertos é compatível com uma taxa verdadeira de cerca de 49% a 94% (intervalo de 95%, conta minha). O corte não tem fonte |
| D10 (não usar quem fala) | dados | Se sustenta: só T3 e T4 marcam |
| D11 e D17 (organização do código e dos documentos) | escolha | Razoável |
| D12 (legendas completas fora do GitHub) | escolha | Se sustenta; complementada por D25 (risco dos Termos do YouTube, R2) |
| D13 (entrada só a transcrição) | escolha | Se sustenta; é a pergunta do projeto |
| D14 (esteira: desenvolvimento T1–T7, homologação T8, produção) | fonte parcial | A homologação tem 3 episódios avaliáveis: é descritiva, não prova nada. Já está dito na D18 |
| D15 (prever ao fim do episódio N; excluir saída dita no vídeo) | dados | Se sustenta. **Risco não resolvido:** as candidatas (quem foi ao Flop e não foi anunciada como salva) foram extraídas da fala só em 17 episódios (D19); em todos os 40 isso ainda é código por escrever |
| D16 (variáveis: desempenho na fala, menções, histórico) | escolha | **Sem teste de que as menções carregam sinal.** É o teste preliminar que falta na tarefa 2.3 |
| D18 e D19 (critério decidido depois da 2.4; conferência por amostra) | dados | Se sustentam; a amostra é de 17 episódios e a extrapolação para os demais é suposição |
| D21 (Brier contra o palpite aleatório, teste de permutação, p < 0,05) | dados + fonte | Se sustenta na simulação do projeto, em R5 (regra própria) e R7 (valor-p). **A frase "o teste de permutação é o recomendado para amostras pequenas" não tem fonte verificada** (R6 trata de testes por permutação, sem essa afirmação no resumo): deve ser reescrita |
| D22 a D25 (plano pelo guia, critérios de sucesso, prazo, legendas) | fonte e escolha | Se sustentam |

## O que o critério pode entregar

Com 40 episódios, só um sinal forte passa (acerto de cerca de 68% ou mais, D21). O resultado mais provável é "sem prova estatística", o que não significa que a fala seja inútil. A D23 já trata isso como resultado honesto, não como fracasso.

## O plano cabe em 20/12?

Depende da fase 3. O trabalho mais incerto é extrair, por código, as candidatas de cada episódio e as menções, com o dicionário de nomes. Opção de corte, se faltar tempo: construir o dicionário só para quem alguma vez foi candidata (quem foi ao Flop), não para as 80 participantes. Não testada.

## Pontos que pedem decisão da autora (um por vez)

1. **Testar já se a fala tem sinal** (hipótese da D16), antes de construir a fase 3. É o teste preliminar da 2.3.
2. Rever o corte de 8 em 10 da D9 (ampliar a amostra de conferência).
3. Reescrever a frase sem fonte da D21.
4. Decidir se o gabarito inteiro da wiki será conferido (D6).
