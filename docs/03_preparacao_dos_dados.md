# Preparação dos dados

*Como a fala vira tabela?*

## Seleção

Que dados entram, quais ficam de fora e por quê.

## Limpeza

O que foi feito com cada problema encontrado, como os nomes escritos pelo som.

### Nomes: como a legenda escreve cada participante

Começamos por aqui, porque contar citações e achar na fala quem está no Flop dependem disso. Vale para as temporadas 1 a 7; a temporada 8, guardada para a prova final, recebe a mesma regra depois.

1. Um programa procura, na fala de cada temporada, palavras parecidas com cada nome do elenco.
2. O assistente lê até 10 trechos sorteados de cada palavra. Ela entra na lista se for a participante em pelo menos 8 de 10 ([decisão 9](decisoes.md#d9)).
3. A contagem é refeita, para ver quantas candidatas continuam sem citação.

**Pronto quando:** cada participante tem as suas formas confirmadas ou a marca "sem dado". **Limite:** quem lê os trechos é o assistente, sem ouvir o áudio.

**Resultado (14/12).** As candidatas sem nenhuma contagem caíram de 41 para 1, em 127 casos; com menos de 3 citações, de 49 para 4. Foram lidos 738 trechos de 90 formas e aprovadas 76 ([respostas](../references/grafias_trechos.csv), [resumo](../references/grafias_nomes.csv), [notebook](../notebooks/03a_limpeza.ipynb)). Entre as recusadas está "natal", que era a data e não a Nathália. Na temporada 4, Rafa Mello também é chamado de Sarah, Sara e Rafael.

- **Sem dado:** só Ella, cujo nome se confunde com "ela".
- **Mhanuela com H:** nas legendas da temporada 1 ela aparece pelo nome que usava na época. A busca usa esse nome, que não é publicado neste repositório ([decisão 8](decisoes.md#d8)); sem o arquivo local que o guarda, as contagens dela não se reproduzem.
- **Deduções:** "wilson" (Huylson) e "marcelos" (Barcellos) não parecem com o nome; entraram porque os trechos falam de quem está competindo e não há outra pessoa com esse nome no elenco.
- **Como repetir:** o programa ([grafias.py](../previsao_cdb/grafias.py)) sugere palavras parecidas e sorteia os mesmos trechos; o julgamento está gravado por vídeo e posição da palavra, sem o texto da legenda.
- **Limites:** quem julgou foi o assistente, sem conferência de outra pessoa; os apelidos que não se parecem com o nome foram lembrados pelo assistente (coluna `origem`), então pode faltar forma. A temporada 8 ainda não foi feita.

## Construção

### Quem está no Flop, pela fala

Duas regras ([flop.py](../previsao_cdb/flop.py)): olhar só o que vem depois de 60% do vídeo e anotar os nomes citados perto de cada frase de anúncio.

Três tentativas, nos 43 episódios das temporadas 1 a 7 ([notebook](../notebooks/03b_construcao.ipynb)):

| Frase de anúncio | Sem nenhum nome | Lista com todas do Flop (em 40) | Quem saiu está na lista (em 43) |
|---|---|---|---|
| qualquer palavra "flop" | 8 | 27 | 30 |
| só frases completas com "flop" | 15 | 13 | 18 |
| "flop" mais outras formas, como "em risco" (atual) | 7 | 29 | 32 |

- **O que se aprendeu:** frases completas estreitam a busca, porque o programa fala do Flop de muitos jeitos. As formas sem a palavra "flop" quase não aparecem, então o ganho é pequeno.
- **Listas vazias:** a [decisão 32](decisoes.md#d32) manda considerar todas que ainda estão na competição, e isso ainda não foi programado. Como teto provisório, usando o elenco inteiro da temporada, quem saiu fica na lista em 39 de 43.
- **Erros em listas com nomes (5 olhados):** um era grafia que faltava (a legenda escreve Weel como "o L"), já corrigido; um é Ella, sem forma confiável; nos outros três o nome é dito um pouco longe da frase de anúncio. Os trechos não foram alargados, para não ajustar sob medida.
- **Limite:** as formas atuais foram escritas depois de ver a primeira tentativa, nos mesmos episódios usados para medir; o resultado tende a parecer melhor do que é.

**Leitor de IA (adotado, [decisão 48](decisoes.md#d48)).** Um assistente lê a fala de um episódio por vez e diz quem está no Flop ([roteiro](../references/roteiro_leitor_flop.md), [respostas](../references/flop_leitor.csv), [programa](../previsao_cdb/leitor.py)).

- **Resultado:** incluiu todas as do Flop em 40 de 40 episódios (a condição era 36; o programa de frases fez 29). Lista igual à da wiki em 36. Quem saiu está na lista em 41 de 43; os outros 2 são Maratonas sem Flop, que vieram vazias. Para elas, um segundo pedido pergunta quem ainda compete ([decisão 32](decisoes.md#d32)); as duas respostas, com 5 participantes cada, ficaram iguais à wiki. Com isso, os 43 episódios têm candidatas e quem saiu está entre elas.
- **Testes** ([registro](../references/flop_leitor_testes.json)): perguntado sem a fala, disse não saber nenhum de 17 episódios; com os nomes do elenco trocados na fala, a resposta acompanhou a troca em 8 de 8.
- **Limites:** os testes não provam que o modelo desconhece o programa; rodar de novo pode mudar respostas; episódios novos dependem de um assistente de IA.

### Pistas: a atenção que cada candidata recebe

O programa conta as citações ([pistas.py](../previsao_cdb/pistas.py), tabela `data/interim/pistas_candidatas.csv`): quantas vezes o nome é dito no episódio, a fatia dela entre as candidatas a fatia média que tinha nos episódios anteriores da temporada e quantas vezes já esteve no Flop (contando também três episódios sem nota, lidos para isso). Nada de episódios seguintes entra na conta.

- **Resultado:** 128 linhas nos 43 episódios. Uma sem dado (Ella, porque a legenda a escreve como "ela"); o histórico fica vazio em 20, a maioria por ser o primeiro episódio da temporada.
- **Divisão do trabalho:** o programa conta o que dá para contar; o que exige entender a fala, como o desempenho na prova, fica para o assistente, com perguntas fechadas antes da leitura.
- **Limite:** ser muito citada pode ser por elogio ou por crítica; a contagem não separa.

## Integração

Uma tabela só, com uma linha por participante em cada episódio.

## Formatação

A tabela pronta para o modelo, sem nenhuma resposta vazada.

*Situação: em andamento. Nomes feitos; quem está no Flop resolvido pelo leitor de IA, as 43 listas de candidatas estão prontas; a atenção está contada; as pistas que exigem entender a fala não foram feitas.*
