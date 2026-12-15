# Modelagem

*Como o palpite é calculado?*

## Escolha da técnica

Regressão logística por episódio ([decisão 49](decisoes.md#d49)). Cada candidata soma pontos pelas pistas, e os pontos viram chances que somam 100% no episódio. Supõe que cada pista pesa do mesmo jeito em todas as temporadas. Foi escolhida por ser simples, o que importa com poucos episódios.

## Desenho do teste

Uma temporada de fora por vez, nas temporadas 1 a 7: o modelo aprende em seis e dá o palpite na sétima ([decisão 14](decisoes.md#d14)). A nota é o erro das chances (escore de Brier), comparado ao de dar chance igual a todas, e só aprova se for menor e difícil de explicar por sorte ([decisão 21](decisoes.md#d21)). Os episódios 1 a 6 da temporada 8 continuam guardados.

## Construção do modelo

Três pistas, todas tiradas só da fala até o fim do episódio: a fatia das citações entre as candidatas, a fatia média nos episódios anteriores e quantas vezes ela já esteve no Flop. Código em [modelo.py](../previsao_cdb/modelo.py), [avaliacao.py](../previsao_cdb/avaliacao.py) e no [notebook](../notebooks/04_modelagem.ipynb).

A segunda tentativa ([decisão 50](decisoes.md#d50)) usa cinco: as três acima e o saldo de elogios e críticas dos jurados na prova principal e na entrega do Flop, contados por um leitor de IA. Quem erra o briefing conta como a mais criticada, quem é salva fica com 0% e a chamada do próximo episódio sai da entrada.

## Avaliação do modelo

| Tentativa | Pistas | Erro do modelo | Erro do palpite por igual | Chance de ser sorte (valor p) | Aprovado |
|---|---|---|---|---|---|
| 1 (14/12/2026) | citações no episódio, citações antes, Flops antes | 0,633 | 0,622 | 0,32 | não |
| 2 (15/12/2026) | as três, sem salvas, mais saldo dos jurados na prova principal e no Flop | 0,613 | 0,528 | 0,57 | não |

São 43 episódios, e erro menor é melhor. Os erros das duas linhas não se comparam entre si: na segunda, o palpite por igual só divide entre as não salvas, na maioria dos episódios duas. Na primeira tentativa, o modelo ficou abaixo do palpite por igual em 4 das 7 temporadas e acima em 3, com destaque para a 3. Nas sete rodadas de ajuste, o sentido de duas pistas se repetiu (mais citada no episódio, menor chance de sair; mais vezes no Flop, maior), mas isso não é prova: as rodadas usam quase os mesmos dados.

Na segunda, o modelo foi pior que o palpite por igual em 4 das 7 temporadas. A maior chance caiu em quem saiu em 26 de 43 episódios, contra 20 esperados num chute, mas essa conta foi feita depois do resultado e não vale como critério.

### Limitação: o júri muda entre temporadas

O modelo supõe que cada pista pesa do mesmo jeito em todas as temporadas, e o júri não é o mesmo em todas. Comparando quem saiu com as outras candidatas, as diferenças entre temporadas ficaram dentro do que o acaso produz nas três pistas da primeira tentativa. Na segunda, o saldo dos jurados na prova do Flop mudou mais do que o acaso explicaria (valor p 0,014). Como foram oito contas, é um alerta, não uma prova. Ficar dentro do acaso também não prova que o julgamento seja igual.

Para saber o que daria para perceber, um [teste com dados inventados](../previsao_cdb/simulacao.py) (no [notebook](../notebooks/04_modelagem.ipynb)) usa o formato da primeira tentativa (todas as candidatas do Flop, sem tirar as salvas) e uma pista bem mais forte que as nossas, e muda o "júri" em algumas temporadas, 100 rodadas por caso. Os percentuais não medem a segunda tentativa, em que quase sempre sobram duas candidatas:

| Caso | Modelo aprovado | Diferença entre temporadas notada |
|---|---|---|
| júri igual em todas | 100% | 5% |
| em 2 de 7 a pista não vale | 70% | 18% |
| em 2 de 7 a pista se inverte | 19% | 73% |
| em 3 de 7 a pista se inverte | 2% | 84% |

Uma mudança parcial pode atrapalhar o modelo sem ser percebida, e com pistas fracas fica ainda mais difícil. Decidido: manter um modelo único, acompanhar o erro por temporada e declarar essa limitação.

*Situação: concluída em 15/12/2026, com revisão independente. Duas tentativas feitas e reprovadas; não entram mais pistas na versão 1.*
