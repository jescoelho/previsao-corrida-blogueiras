# Entendimento dos dados

*O que os dados mostram?*

## Coleta

*O que foi coletado e dá para refazer?* O passo a passo está no [registro da coleta](../references/coleta.md).

### O que foi coletado?

As **legendas** de 68 vídeos, das temporadas 1 a 8, e a **tabela de resultados da wiki**, uma por temporada. As duas coletas foram feitas pelo navegador em 07/12/2026.

### De onde vem cada uma?

- **Legendas:** do painel "Mostrar transcrição" do YouTube, em cada vídeo. Ficam só no computador, porque são conteúdo do canal.
- **Wiki:** das páginas de temporada da wiki feita por fãs, sem editar o texto.

### Dá para refazer?

- **Wiki:** sim. O [programa](../coleta/extrair_tabela_wiki.js) foi escrito em 14/12/2026 e, nas temporadas 1 a 7, trouxe o mesmo que a cópia original. A temporada 8 mudou porque ainda está no ar.
- **Legendas:** sim, vídeo por vídeo. Há um [programa que lê um vídeo](../coleta/extrair_transcricao_youtube.js) e outro que [gera o arquivo](../coleta/exportar_transcricoes_youtube.js). Em 14/12, dois vídeos relidos saíram iguais à cópia original. Legendas automáticas podem mudar com o tempo.

### O que isso muda?

A cópia de 07/12 é a base do projeto. Uma coleta nova não a substitui.

## Descrição

*O que há nas legendas e na wiki?* As contas estão no [notebook de descrição](../notebooks/02a_descricao.ipynb).

### De onde vêm os dados?

De duas fontes: as **legendas** dos vídeos no YouTube e a **tabela da wiki** feita por fãs. As duas se ligam pela temporada e pelo número do episódio. Todo vídeo tem o seu episódio na wiki; só o episódio 7 da temporada 8 está na wiki e não tem vídeo.

### Quanto há?

São 8 temporadas, 68 vídeos, 94 horas e cerca de 940 mil palavras. Há 80 participações, de 69 pessoas diferentes (algumas voltaram em outra temporada).

### O que há em cada fonte?

Cada **legenda** é uma lista de trechos, com o momento do vídeo e o que foi dito. Só 17 vídeos dizem quem está falando: todos os da temporada 3 e quase todos os da 4.

A **wiki** traz, para cada participante, o nome, a colocação final, foto, idade e cidade (na temporada 6, a temporada e a colocação originais) e o resultado em cada episódio. São 706 linhas de resultado, e 195 estão vazias. O projeto usa o nome, a colocação e os resultados; foto, idade e cidade ficam de fora.

### O que dá para aproveitar?

Nas temporadas 1 a 7, **43 dos 62 vídeos recebem nota**. Os outros 19:

| Motivo | Vídeos |
|---|---|
| Final | 7 |
| O vídeo revela quem saiu | 6 |
| Ninguém sai | 5 |
| Repescagem | 1 |

Na temporada 8, guardada para a prova final, 3 dos 6 vídeos recebem nota.

Em cada episódio, só algumas participantes podem sair (as **candidatas**): as do Flop ou, sem Flop, todas que ainda competem. Quanto menos candidatas, mais fácil acertar no chute. Para contar, usei a wiki; no palpite, isso terá de vir da fala.

| Candidatas no episódio | Quantos episódios |
|---|---|
| 2 | 20 |
| 3 | 12 |
| 4 | 7 |
| 5 | 3 |
| 8 | 1 |

Os vídeos que revelam quem saiu são só os já identificados. Se aparecerem outros, os 43 diminuem.

### O que isso muda?

- **Os episódios têm tamanhos muito diferentes:** de 6 mil a 56 mil palavras, com 13 mil no episódio típico. Contar quantas vezes alguém é citada terá de levar isso em conta.
- **Na maioria das legendas não se sabe quem fala**, como já se supunha.
- **A base é pequena:** 43 episódios pode ser pouco para provar que a fala ajuda.

## Qualidade

- **Entrega:** a lista de problemas (legendas incompletas ou estranhas, nomes escritos errado) e o que fazer com cada um.
- **Pronto quando:** todas as legendas foram conferidas, com a regra do que é "estranho" escrita antes de olhar.
- **Depende de:** descrição.

## Exploração

**Pistas a procurar na fala**, anotadas antes de comparar com quem saiu:

1. **Como foi neste episódio:** elogios e críticas dos jurados, e quem foi anunciada no Flop.
2. **Como vinha indo:** quantas vezes já esteve no Flop ou venceu, segundo o que se falou.
3. **Quanta atenção recebeu:** quantas vezes é citada, considerando o tamanho do episódio.
4. **Quanto ela movimenta o programa:** humor, carisma, conflitos e bordões ligados ao nome dela. Hipótese: quem movimenta mais sai menos.

A primeira exploração olha a terceira pista, a mais simples de contar.

- **Entrega:** primeiros achados, incluindo a resposta para "a candidata mais citada é quem sai?", comparada com o palpite por igual.
- **Como:** nos episódios das temporadas 1 a 7 em que a fala já foi [conferida](../data/interim/2_3_conferencia_flop_amostra.csv) e que recebem nota. Antes, anotar o nome das candidatas de cada um.
- **Pronto quando:** há uma linha por episódio e um parágrafo dizendo o que isso muda no plano. São poucos episódios: indica um caminho, não prova nada.
- **Depende de:** descrição e qualidade.

*Situação: coleta e descrição feitas; a próxima é a qualidade.*
