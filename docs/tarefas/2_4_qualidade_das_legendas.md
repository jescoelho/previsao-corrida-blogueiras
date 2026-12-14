# 2.4 Completude e valores atípicos das legendas

**Estado:** próximo · **Fase:** 2 Entendimento dos dados · **Cartão:** "Completude e valores atípicos das legendas"

- **Objetivo:** saber se alguma das 68 legendas está incompleta ou estranha (curta demais, longa demais, com buracos) antes de confiar nas contagens de menções.
- **Pronto quando:** (1) existe `data/interim/2_4_qualidade_das_legendas.csv`, uma linha por legenda, com colunas de alerta e o critério de "atípico" escrito antes de olhar os resultados; (2) o notebook 02 tem a seção, executada sem erro, com as soluções possíveis para cada problema achado (guia 2.4).
- **Fora do escopo:** a conferência do gabarito da wiki (feita só por amostra; conferir tudo é decisão pendente) e a correção das legendas, que só se decide depois de saber o que está errado.
- **Entradas:** [medidas das legendas por episódio](../../data/interim/2_2_legendas_por_episodio.csv) (palavras, duração, palavras por minuto; o novo arquivo parte dela) · [como foram coletadas](../../references/coleta.md).
- **Saídas:** [notebook 02](../../notebooks/02_entendimento_dos_dados.ipynb) · pasta [data/interim](../../data/interim/).
- **Depende de:** nada pendente (a descrição dos dados, 2.2, já existe).
- **Alimenta:** 3.2 Dicionário de nomes (especificação criada quando entrar em Próximo).
- **Decisões:** nenhuma ainda.
- **Resultado:** (vazio até concluir).
