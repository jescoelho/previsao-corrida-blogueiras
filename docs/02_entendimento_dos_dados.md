# Entendimento dos dados

*Dá para responder quem sai com esses dados?*

Cada parte responde um pedaço dessa pergunta e parte do que a anterior deixou:

1. **Coleta:** temos o material?
2. **Descrição:** quanto dele serve?
3. **Qualidade:** dá para confiar no que serve?
4. **Exploração:** conseguimos contar cada candidata?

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

- **Há quem volte em outra temporada:** são 80 participações de 69 pessoas. Falta decidir, na preparação, se o histórico de antes conta.
- **É uma base pequena:** 43 episódios podem ser poucos para provar que a fala ajuda.
- **Os episódios têm tamanhos diferentes:** nos 43, de 6 mil a 16 mil palavras, com 13 mil no episódio típico. Contar citações terá de levar isso em conta.
- **Na maioria das legendas não se sabe quem fala:** só 17 vídeos, das temporadas 3 e 4, dizem.

**Falta saber se o que está nas legendas e na wiki é confiável.**

## Qualidade: dá para confiar no que serve?

**Sim, com uma ressalva nos nomes.** As conferências estão no [notebook de qualidade](../notebooks/02b_qualidade.ipynb).

- **As legendas estão inteiras?** Nos vídeos que recebem nota, não há sinal de pedaço faltando: nem mais de 5 minutos sem fala, nem pouca fala para a temporada, nem Flop sem a palavra "flop". Um corte no fim passaria, porque não temos a duração real dos vídeos.
- **O vídeo entrega a resposta?** Não achamos caso novo além dos já retirados. Uma pista sem nome passaria. A prévia do próximo episódio, no fim do vídeo, continua na fala ([decisão 46](decisoes.md#d46)); ela pode mostrar quem continua.
- **O gabarito faz sentido?** A wiki não se contradiz: ninguém compete depois de eliminada, e os Flops sem saída se confirmam no que veio depois. Isso não prova que cada eliminada está certa.
- **Os nomes aparecem certos?** Nem sempre. Comparando quatro vídeos que têm legenda feita por pessoas e automática, a automática escreve o nome igual em 5 de cada 10 vezes, e em quase 9 se contarmos grafias próprias, como "dakota" para DaCota. Alguns continuam ruins: Weel (4 em 10), Luna (6), Elay e Elu (7) ([contagens](../data/interim/qualidade_nomes_legenda.csv)). O "9 em 10" é otimista, porque as grafias foram escolhidas depois de ver os erros.

Por causa dos nomes, a preparação terá uma lista de grafias por participante; uma grafia entra se for a participante em pelo menos 8 de 10 trechos sorteados. Sem grafia confiável, o nome fica como "sem dado", nunca zero.

### A fala diz quem está no Flop?

Nos 17 episódios sorteados e lidos antes ([decisão 19](decisoes.md#d19)), disse. Nos outros, não foi verificado. É a primeira coisa que a preparação precisa resolver, porque no palpite as candidatas terão de vir da fala.

**Falta saber se dá para tirar desse material uma contagem para cada candidata.**

## Exploração: conseguimos contar cada candidata?

**Ainda não.** Onde a legenda é automática, muitas somem da contagem porque o nome é escrito de outro jeito. As contas estão no [notebook de exploração](../notebooks/02c_exploracao.ipynb). Não olhamos quem saiu.

O gráfico no notebook mostra o problema por temporada: sem citação ficam 16 de 21 casos na temporada 7 e nenhum nas temporadas 3 e 4.

Nos 43 episódios, há 127 casos de "uma candidata em um episódio":

- **40 não têm nenhuma citação**, mesmo estando no Flop. Em 35 deles há na fala uma palavra parecida, como "paloma" para Palloma ou "jordan" para Jordann.
- **48 têm menos de 3**, o limite combinado antes de rodar. Eles se espalham por 27 dos 43 episódios.
- **Nas temporadas 3 e 4**, com legenda feita por pessoas, só um caso ficou abaixo do limite. O nome de quem fala, que essa legenda põe entre colchetes, não conta como citação.

O que a preparação precisa resolver:

- **Montar a lista de grafias**, testando cada palavra parecida com a regra dos 8 em 10 trechos. A semelhança sozinha não basta.
- **Tratar quem não tem palavra parecida**, como quem usava outro nome na época; Ella fica sem dado, porque o nome se confunde com "ela".
- **Conferir contagens a mais**: nomes que também são palavras comuns ainda não foram verificados.
- **Comparar candidatas dentro do mesmo episódio**, para o tamanho não pesar. Com tantos zeros, ainda não dá para medir quanto ele muda a contagem.

**Pistas previstas para depois**, anotadas antes de comparar com quem saiu:

1. **Como foi neste episódio:** elogios e críticas dos jurados, e quem foi anunciada no Flop.
2. **Como vinha indo:** quantas vezes já esteve no Flop ou venceu, segundo o que se falou.
3. **Quanta atenção recebeu:** quantas vezes é citada, considerando o tamanho do episódio.
4. **Quanto ela movimenta o programa:** humor, carisma, conflitos e bordões ligados ao nome dela. Hipótese: quem movimenta mais sai menos.

*Situação: coleta, descrição, qualidade e exploração feitas; a revisão independente foi feita em 14/12 e os pontos dela, corrigidos.*
