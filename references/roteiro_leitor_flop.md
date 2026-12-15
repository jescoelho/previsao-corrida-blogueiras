# Roteiro do leitor do Flop

Usado em 14/12/2026 com um assistente Claude (modelo Sonnet 5.5), um assistente novo a cada grupo de arquivos, com no máximo um episódio por temporada em cada grupo, para nenhum ver o que vem depois.

Os arquivos de entrada são montados por `previsao_cdb.leitor.preparar()` e ficam fora do GitHub, porque contêm a legenda.

## Texto entregue ao assistente

> Tarefa de leitura. Leia somente os arquivos da pasta indicada. Não leia nenhum outro arquivo, não pesquise na web, não use ferramentas do computador da pessoa e não use conhecimento de fora sobre o programa. Cada arquivo é independente: tem o elenco de uma temporada de um reality de blogueiras e a legenda automática (sem pontuação confiável, sem marca de quem fala, nomes podem sair errados) de um vídeo. Leia cada arquivo inteiro, em partes se preciso.
>
> Para cada vídeo, responda: quem foi colocado no Flop FORMADO neste vídeo (o grupo que disputa a prova do Flop cuja saída ainda será decidida)? Não é o Flop do episódio anterior, cujo resultado costuma ser anunciado no começo. Inclua todas as que entraram nesse Flop, mesmo que depois vençam a prova ou se salvem. Use o nome oficial do elenco. Se o anúncio só disser os vencedores e ficar claro que o restante está no Flop, deduza pelo que foi dito no vídeo. Se não der para saber, devolva lista vazia.
>
> Resposta final: apenas um JSON, lista de objetos {"video":"videoNN","flop":["Nome oficial"],"apoio":"trecho de no máximo 12 palavras","certeza":"alta|media|baixa"}.

## Quando o episódio não tem Flop

Se a primeira resposta vier vazia, um assistente novo recebe o mesmo arquivo com esta pergunta (usada na T6 ep. 9 e na T7 ep. 7, as Maratonas):

> Responda: quais participantes do elenco ainda estão na competição neste vídeo, ou seja, entram nas provas ou desafios deste episódio valendo vaga? Inclua quem vence um desafio e se salva. Não inclua convidados nem quem já saiu antes.
>
> Resposta final: apenas um JSON {"competindo":["Nome oficial"],"apoio":"trecho de no máximo 12 palavras","certeza":"alta|media|baixa"}.

A coluna `pergunta` de `flop_leitor.csv` diz qual das duas gerou cada linha.

## Cuidados

- O trecho de apoio não é publicado; guarda-se só a posição dele na fala (número da palavra).
- A mesma forma de ler vale na temporada 8 e ao vivo.
