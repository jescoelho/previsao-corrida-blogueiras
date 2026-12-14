# 2.3 Teste de sinal mais simples

**Estado:** agora · **Fase:** 2 Entendimento dos dados · **Cartão:** "Teste de sinal mais simples"

- **Objetivo:** ver, sem modelo, se a candidata mais citada no episódio é quem sai. Responde se vale investir nas variáveis de menção. Exploratório: não conta para o critério de aprovação.
- **Pronto quando:** (1) existe `data/interim/2_3_sinal_mais_citada.csv`, uma linha por episódio dos 17 anotados, com a mais citada, a eliminada no gabarito e se acertou; (2) o notebook 02 tem a seção com a taxa de acerto e a comparação com o acaso, executado sem erro; (3) o relatório diz achados, hipóteses e impacto no projeto (guia 2.3).
- **Fora do escopo:** o modelo, o dicionário de nomes (3.2) e as variáveis de desempenho; a anotação dos 17 episódios já feita não se refaz. Com 17 episódios o teste só indica se vale seguir, não prova nada.
- **Entradas:** [os 17 episódios anotados](../../data/interim/2_3_conferencia_flop_amostra.csv) · [menções já contadas](../../data/interim/2_4_mencoes_por_participante_episodio.csv). A anotação guarda só quantas candidatas sobram, não os nomes: definir ao começar.
- **Saídas:** [notebook 02](../../notebooks/02_entendimento_dos_dados.ipynb) · pasta [data/interim](../../data/interim/).
- **Depende de:** nada pendente (a descrição dos dados, 2.2, já existe).
- **Alimenta:** [3.1 Tabela mínima](3_1_tabela_minima.md).
- **Decisões:** [D26, ordem de trabalho com o teste de sinal primeiro](../decisoes.md#d26) · [D21, critério de aprovação](../decisoes.md#d21) · [D19, os 17 episódios anotados](../decisoes.md#d19).
- **Resultado:** (vazio até concluir).
