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

**Resultado (14/12).** As candidatas sem nenhuma contagem caíram de 41 para 3, em 127 casos; com menos de 3 citações, de 49 para 6. Foram lidos 728 trechos de 89 formas e aprovadas 75 ([respostas](../references/grafias_trechos.csv), [resumo](../references/grafias_nomes.csv), [notebook](../notebooks/03a_limpeza.ipynb)). Entre as recusadas está "natal", que era a data e não a Nathália. Na temporada 4, Rafa Mello também é chamado de Sarah, Sara e Rafael.

- **Sem dado:** Mhanuela com H, nos dois episódios dela, e Ella, cujo nome se confunde com "ela".
- **Deduções:** "wilson" (Huylson) e "marcelos" (Barcellos) não parecem com o nome; entraram porque os trechos falam de quem está competindo e não há outra pessoa com esse nome no elenco.
- **Como repetir:** o programa ([grafias.py](../previsao_cdb/grafias.py)) sugere palavras parecidas e sorteia os mesmos trechos; o julgamento está gravado por vídeo e posição da palavra, sem o texto da legenda.
- **Limites:** quem julgou foi o assistente, sem conferência de outra pessoa; os apelidos que não se parecem com o nome foram lembrados pelo assistente (coluna `origem`), então pode faltar forma. A temporada 8 ainda não foi feita.

## Construção

As pistas tiradas da fala, como quantas vezes cada uma é citada.

## Integração

Uma tabela só, com uma linha por participante em cada episódio.

## Formatação

A tabela pronta para o modelo, sem nenhuma resposta vazada.

*Situação: em andamento, pelos nomes.*
