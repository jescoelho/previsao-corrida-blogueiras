# Roteiro do leitor de notas (decisão 50)

Cada leitor recebe um arquivo por episódio, com o elenco, a fala do vídeo e as candidatas ao Flop.

> Leia só os arquivos entregues, sem web e sem conhecimento de fora. Cada arquivo é independente. No fim do vídeo pode haver uma prévia do próximo episódio: ache onde ela começa e não use nada dali em diante.
>
> Para cada candidata listada, responda:
> - `entrega_flop`: o que os jurados disseram da entrega dela na prova do Flop deste vídeo. -2 muito criticada, -1 mais criticada que elogiada, 0 equilibrado, 1 mais elogiada, 2 muito elogiada, null se não há comentário sobre ela.
> - `erro_briefing`: true só se for dito que ela descumpriu o pedido da prova do Flop. Nesse caso `entrega_flop` é -2.
> - `prova_principal`: a mesma escala, para o que os jurados disseram dela na prova principal deste vídeo.
> - `salva`: true se, neste vídeo, for anunciado que ela está salva e não pode sair.
>
> Para o vídeo, `previa`: as primeiras palavras da prévia (até 10), ou null se não houver.
>
> Resposta: só um JSON, lista de {"video", "previa", "candidatas": [{"nome", "entrega_flop", "erro_briefing", "prova_principal", "salva"}]}.

## Teste de desempate (contagem e comparação)

Mesmos cuidados acima. Para a prova principal e para a entrega do Flop, nesta ordem:

> 1. Contagem: para cada candidata, quantos pontos diferentes os jurados criticaram e quantos elogiaram (repetição não conta). Sem comentário sobre ela, null.
> 2. Comparação: entre as candidatas não salvas, grupos em ordem, da mais criticada para a menos criticada. Quem empata fica no mesmo grupo. Sem comentário para comparar, null.

## Pergunta sobre o briefing (usada na leitura completa)

> Para cada candidata e para cada prova (principal e Flop): foi dito que ela descumpriu o pedido da prova? true ou false.

## Leitura completa (43 episódios, 15/12/2026)

Oito grupos, um assistente novo por grupo, no máximo um episódio por temporada em cada um.

> Cada arquivo é independente e traz as candidatas ao Flop, o elenco e a legenda de um vídeo. No fim pode haver uma prévia do próximo episódio: não use nada dela.
>
> Há duas provas por vídeo: "principal" e "flop" (a entrega na prova do Flop deste vídeo; comentários sobre o Flop de um episódio anterior, em retrospectiva, não contam). Para cada candidata e cada prova:
> - quantos pontos diferentes os jurados criticaram e quantos elogiaram (repetição não conta); sem comentário sobre ela, null;
> - briefing: foi dito que ela descumpriu o pedido da prova? true ou false.
>
> salva: true se, neste vídeo, for anunciado que ela está salva e não pode sair.
>
> previa: as primeiras 10 palavras da prévia, copiadas exatamente como estão no arquivo, ou null.

## Erro de briefing, definição com exemplos (15/12/2026)

Substitui a pergunta anterior sobre o briefing. Os exemplos são genéricos, para não revelar nenhum episódio.

> erro de briefing: os jurados dizem que faltou algo obrigatório e objetivo da prova.
> Conta: não entregar no tempo ou entregar incompleto; duração ou formato diferente do pedido; deixar de fora um item obrigatório (produto, marca, informação exigida); fazer outra coisa, fora do tema pedido.
> Não conta: acabamento ruim, pouca criatividade, nervosismo ou falta de energia; sugestão de que poderia ter feito diferente; cumprir o pedido, mas mal.
