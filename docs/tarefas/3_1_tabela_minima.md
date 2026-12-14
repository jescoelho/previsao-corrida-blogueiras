# 3.1 Selecionar os dados e montar a tabela mínima

**Estado:** próximo · **Fase:** 3 Preparação dos dados (versão mínima de 3.1, 3.3 a 3.5) · **Cartão:** "Selecionar os dados e montar a tabela mínima"

- **Objetivo:** uma tabela com uma linha por participante e episódio avaliável e as menções cruas como única variável, para a primeira linha completa (D26).
- **Pronto quando:** (1) o notebook 03 diz o que entra e o que fica fora, com o motivo; (2) `data/processed/base_minima.csv` é gerada por `python -m previsao_cdb.montar_base`, sem edição manual; (3) os episódios da lista de saída dita no vídeo não aparecem na avaliação.
- **Fora do escopo:** o dicionário de nomes (3.2), as variáveis de desempenho e histórico (3.3 completa) e o modelo; aqui entram só as menções cruas.
- **Entradas:** [menções já contadas](../../data/interim/2_4_mencoes_por_participante_episodio.csv) (hoje geradas no notebook 02; esta tarefa move o código para `previsao_cdb/`) · [gabarito](../../data/processed/eliminacoes.csv) · [lista de exclusões](../../previsao_cdb/dados.py).
- **Saídas:** `notebooks/03_preparacao_dos_dados.ipynb` e [montar_base](../../previsao_cdb/montar_base.py) (a base antiga usa o histórico da wiki e será refeita).
- **Depende de:** [2.3 Teste de sinal](2_3_teste_de_sinal.md).
- **Alimenta:** 4.1 Escolher a técnica (especificação criada quando entrar em Próximo).
- **Decisões:** [D15, vazamento](../decisoes.md#d15) · [D16, variáveis iniciais](../decisoes.md#d16).
- **Resultado:** (vazio até concluir).
