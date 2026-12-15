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
