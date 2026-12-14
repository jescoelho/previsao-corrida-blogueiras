# Entendimento dos dados

*Dá para responder quem sai com esses dados?*

Cada parte responde um pedaço dessa pergunta e parte do que a anterior deixou:

1. **Coleta:** temos o material?
2. **Descrição:** quanto dele serve?
3. **Qualidade:** dá para confiar no que serve?
4. **Exploração:** nele, aparece alguma pista?

## Coleta: temos o material?

**Sim.** Temos as **legendas** de 68 vídeos, das temporadas 1 a 8, que são o que se falou, e a **tabela de resultados da wiki** feita por fãs, que diz quem saiu. As duas foram coletadas em 07/12/2026.

Dá para coletar de novo: em 14/12, dois vídeos relidos saíram iguais, e a wiki só mudou na temporada 8, que ainda está no ar. A cópia de 07/12 continua sendo a base. O passo a passo está no [registro da coleta](../references/coleta.md). As legendas ficam só no computador, porque são conteúdo do canal.

**Falta saber quanto desse material serve para testar um palpite.**

## Descrição: quanto dele serve?

**Nas temporadas 1 a 7, 43 dos 62 vídeos recebem nota**, ou seja, entram na conta de acertos e erros. A temporada 8 fica guardada para a prova final, com 3 de 6 vídeos. As contas estão no [notebook de descrição](../notebooks/02a_descricao.ipynb).

Os outros 19 vídeos ficam de fora:

| Motivo | Vídeos |
|---|---|
| Final | 7 |
| O vídeo revela quem saiu | 6 |
| Ninguém sai | 5 |
| Repescagem | 1 |

Em cada episódio, só algumas participantes podem sair (as **candidatas**): as do Flop ou, sem Flop, todas que ainda competem. Quanto menos candidatas, mais fácil acertar no chute.

| Candidatas no episódio | Quantos episódios |
|---|---|
| 2 | 20 |
| 3 | 12 |
| 4 | 7 |
| 5 | 3 |
| 8 | 1 |

O que mais importa do material:

- **É uma base pequena:** 43 episódios podem ser poucos para provar que a fala ajuda.
- **Os episódios têm tamanhos muito diferentes:** de 6 mil a 56 mil palavras, com 13 mil no episódio típico. Contar citações terá de levar isso em conta.
- **Na maioria das legendas não se sabe quem fala:** só 17 vídeos, das temporadas 3 e 4, dizem.

**Falta saber se o que está nas legendas e na wiki é confiável.**

## Qualidade: dá para confiar no que serve?

**Sim, com uma ressalva nos nomes.** As conferências estão no [notebook de qualidade](../notebooks/02b_qualidade.ipynb).

- **As legendas estão inteiras?** Nos vídeos que recebem nota, não há sinal de pedaço faltando: nem mais de 5 minutos sem fala, nem pouca fala para a temporada, nem Flop sem a palavra "flop". Um corte no fim passaria, porque não temos a duração real dos vídeos.
- **O vídeo entrega a resposta?** Não achamos caso novo além dos já retirados. Uma pista sem nome passaria.
- **O gabarito faz sentido?** A wiki não se contradiz: ninguém compete depois de eliminada, e os Flops sem saída se confirmam no que veio depois. Isso não prova que cada eliminada está certa.
- **Os nomes aparecem certos?** Nem sempre. Comparando quatro vídeos que têm legenda feita por pessoas e automática, a automática escreve o nome igual em 5 de cada 10 vezes, e em quase 9 se contarmos grafias próprias, como "dakota" para DaCota. Alguns continuam ruins: Weel (4 em 10), Luna (6), Elay e Elu (7) ([contagens](../data/interim/qualidade_nomes_legenda.csv)). O "9 em 10" é otimista, porque as grafias foram escolhidas depois de ver os erros.

Por causa dos nomes, a preparação terá uma lista de grafias por participante; uma grafia entra se for a participante em pelo menos 8 de 10 trechos sorteados. Sem grafia confiável, o nome fica como "sem dado", nunca zero.

**Falta saber se, nesse material, aparece alguma pista sobre quem sai.**

## Exploração: aparece alguma pista?

**Ainda não sabemos.**

Pistas a procurar na fala, anotadas antes de comparar com quem saiu:

1. **Como foi neste episódio:** elogios e críticas dos jurados, e quem foi anunciada no Flop.
2. **Como vinha indo:** quantas vezes já esteve no Flop ou venceu, segundo o que se falou.
3. **Quanta atenção recebeu:** quantas vezes é citada, considerando o tamanho do episódio.
4. **Quanto ela movimenta o programa:** humor, carisma, conflitos e bordões ligados ao nome dela. Hipótese: quem movimenta mais sai menos.

A primeira exploração olha a terceira pista, a mais simples de contar.

- **Entrega:** primeiros achados, incluindo a resposta para "a candidata mais citada é quem sai?", comparada com o palpite por igual.
- **Como:** nos 43 episódios das temporadas 1 a 7 que recebem nota, com um programa. Quem estava no Flop vem da wiki, só para explorar: no palpite final, isso terá de vir da fala.
- **Pronto quando:** há uma linha por episódio e um parágrafo dizendo o que isso muda no plano. São poucos episódios: indica um caminho, não prova nada.
- **Depende de:** descrição e qualidade.

*Situação: coleta, descrição e qualidade feitas; falta a exploração.*
