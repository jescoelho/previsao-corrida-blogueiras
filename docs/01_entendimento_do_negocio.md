# Entendimento do negócio

*Quem vai sair?*

Fim do episódio da **Corrida das Blogueiras**. Duas participantes disputaram o Flop, e quem saiu só vai ser revelada na semana que vem.

Se você só tivesse o que foi **falado** até ali, em quem apostaria?

```
Fulana    █████████████░░░░░░░  65%
Beltrana  ███████░░░░░░░░░░░░░  35%
```
*(exemplo inventado)*

Este projeto tenta responder isso com dados: **só pelo que se falou até ali, qual é a chance de cada uma sair? E esse palpite é melhor do que dividir por igual?**

## Objetivos

*O que quero descobrir, e para quem?*

### O programa

A Corrida das Blogueiras é um reality show do canal Diva Depressão, no YouTube.

```mermaid
flowchart LR
  A[Prova] --> B[As piores vão para o Flop] --> C[Uma é eliminada] --> D[Revelação no episódio seguinte]
```

- **Flop:** a prova em que as piores disputam para ficar.
- **Candidata:** quem ainda pode sair quando o episódio acaba.

### Por que este projeto

É um projeto pessoal de portfólio, feito para quem é curioso, talvez conheça o programa e não entende nada de dados. A ideia é mostrar o caminho inteiro: pegar texto falado e bagunçado, transformar em palpite e dizer quanto dá para confiar nele.

Na busca que fiz, que não foi completa, não achei outro trabalho que use a fala do próprio programa, em português, para prever uma eliminação decidida por júri.

### O que espero do projeto

Para o projeto como um todo, quero que ele seja:

- **honesto:** o resultado é publicado como sair;
- **refazível:** outra pessoa consegue repetir as contas;
- **compreensível:** uma pessoa que conheça o programa, mas não entenda de dados, lê e consegue contar com as palavras dela a pergunta e a resposta.

## Situação

*O que tenho, e o que pode atrapalhar?*

### Recursos

- Legendas de 68 vídeos, das temporadas 1 a 8, coletadas em 07/12/2026: feitas por pessoas nas temporadas 3 e 4, automáticas nas demais.
- A tabela da wiki, com 80 participações, de 69 pessoas diferentes.
- Um computador pessoal e programas gratuitos (Python e Git).
- Uma pessoa, que faz e decide, com um assistente de IA (Claude) como apoio.

### Riscos e cuidados

- **São poucos episódios: 43.** Pode faltar prova mesmo que a fala ajude. Nesse caso, digo isso.
- **A legenda escreve os nomes pelo som.** Vou montar uma lista de grafias e conferir por amostra.
- **A legenda nem sempre mostra quem está falando.** O palpite não vai depender disso.
- **A wiki pode ter erro.** Casos duvidosos são conferidos na própria fala.
- **A fala pode não dizer quem está no Flop.** Nos 17 episódios que conferi, diz. Nos outros, ainda é suposição. Quando não disser, todas que ainda estão na competição, pelo que se falou até ali, viram candidatas.
- **Há quem volte em outra temporada.** São 80 participações de 69 pessoas. Antes de montar o histórico, falta decidir se o que aconteceu em uma temporada anterior conta.
- **As legendas podem mudar no YouTube.** A data da coleta fica registrada.
- **O direito de usar as legendas não está confirmado.** Os termos do YouTube restringem coleta automática e reprodução. Publico contagens, resultados e trechos curtos usados como evidência, nunca as legendas completas.

### O que estou supondo

Coisas que o projeto toma como verdade sem ter provado (revistas em 14/12, depois do [entendimento dos dados](02_entendimento_dos_dados.md)):

- O que se fala no episódio traz alguma pista sobre quem sai.
- A wiki acerta quem saiu.
- Pela fala dá para saber quem ainda está na competição.
- As temporadas são parecidas o bastante: o que o modelo aprende em umas vale nas outras.
- A legenda é boa o bastante: os erros dela não apagam as pistas. **Em dúvida desde 14/12:** 40 de 127 candidatas ficaram sem nenhuma citação, provavelmente porque a legenda automática escreve o nome de outro jeito. A preparação precisa resolver isso.

### Custo e benefício

O custo é o meu tempo. O ganho é uma peça de portfólio, mesmo que a resposta seja "não deu para provar".

## Metas de análise

*Como a pergunta vira conta, e quando ela está respondida?*

### O que o modelo pode ouvir

O que foi dito no episódio e nos anteriores, como quem acompanha a temporada. **Nunca o seguinte**, que entrega a resposta.

```mermaid
flowchart LR
  A[Episódios anteriores] --> B[Episódio de agora] --> P((Palpite)) -.-> C[Episódio seguinte: fica de fora]
```

Uma tabela feita por fãs (a wiki do programa) diz quem saiu de verdade. Ela serve para corrigir o palpite e, na hora de fazê-lo, só como lista de nomes do elenco, para saber quem procurar na fala. Quem está no Flop e quem saiu não vêm dela.

### Critério de sucesso

A régua é o **palpite por igual**: com duas candidatas, 50% para cada; com três, um terço.

O modelo recebe uma **nota de erro** (conhecida como escore de Brier): quanto menor, melhor, e errar com muita certeza pesa mais. Deu certo se:

1. o erro dele for menor que o do palpite por igual; **e**
2. se sorteássemos ao acaso quem sai, menos de 1 em cada 20 sorteios desse uma nota tão boa quanto a do modelo.

A nota que vale é a média nas temporadas 1 a 7, sempre em episódios que o modelo não usou para aprender. A temporada 8 fica guardada para uma prova final, feita uma única vez.

A regra está escrita antes de qualquer resultado e não muda depois.

### Quais episódios recebem nota

Normalmente, as candidatas são quem está no Flop.

| Situação | Recebe nota? | Observação |
|---|---|---|
| Sai uma participante | Sim | O caso normal |
| Saem duas | Sim | As duas contam |
| Semifinal sem Flop | Sim | Mostrada também à parte |
| Ninguém sai | Não | A fala vale para os próximos |
| Repescagem | Não | A fala vale para os próximos |
| Só há desistência | Não | Desistir não é ser eliminada |
| O vídeo revela quem saiu | Não | A resposta já está dada |
| Final | Não | Escolhe a vencedora (extensão futura) |

## Plano

*Em que ordem vou fazer?*

```mermaid
flowchart LR
  A[Entendimento dos dados] --> B[Preparação] --> C[Modelagem] --> D[Avaliação] --> E[Implantação]
```

- [Entendimento dos dados](02_entendimento_dos_dados.md): entram as legendas e a wiki; sai o retrato do que há e dos problemas.
- [Preparação dos dados](03_preparacao_dos_dados.md): entram esses dados; sai uma tabela com uma linha por candidata em cada episódio.
- [Modelagem](04_modelagem.md): entra a tabela; sai a chance de cada candidata.
- [Avaliação](05_avaliacao.md): entram as chances e quem saiu; sai a resposta: deu certo ou não.
- [Implantação](06_implantacao.md): entra o resultado; saem o relatório e o palpite ao vivo.

Cada etapa depende da anterior e termina com uma revisão independente. Voltar atrás é normal. Só a próxima está detalhada. Não marquei datas nem duração, por escolha.

### Ferramentas

Escolho pelo que dá para explicar, funciona com poucos dados, roda no meu computador e devolve porcentagens. Na ordem em que pretendo testar:

1. **Palpite por igual:** é a régua.
2. **A mais citada sai:** muito simples, mas não dá porcentagens.
3. **Regressão logística:** uma espécie de placar, em que cada pista soma ou tira pontos. É a principal aposta.
4. **Modelos grandes, como redes neurais:** por último, porque pedem muitos dados e são difíceis de explicar.

Nenhuma delas foi testada ainda.
