"""
Teste com dados inventados: e se o júri mudasse de uma temporada para outra?

Mantém os episódios e o número de candidatas, inventa uma pista forte e sorteia
quem sai. Em algumas temporadas a pista perde o efeito ou passa a valer ao
contrário. Não usa o que aconteceu no programa.
"""
import numpy as np
import pandas as pd

from previsao_cdb import avaliacao, modelo

CENARIOS = {  # nome: (quantas temporadas diferem, peso da pista nelas)
    "júri igual em todas": (0, 1),
    "em 2 de 7 a pista não vale": (2, 0),
    "em 2 de 7 a pista se inverte": (2, -1),
    "em 3 de 7 a pista se inverte": (3, -1),
}


def _valor_p(dif, temporada, rng, n=300):
    """As temporadas diferem mais que grupos ao acaso? (valor p por permutação)"""
    nomes = np.unique(temporada)

    def espalhamento(t):
        return sum((t == k).sum() * (dif[t == k].mean() - dif.mean()) ** 2 for k in nomes)

    visto = espalhamento(temporada)
    maiores = sum(espalhamento(rng.permutation(temporada)) >= visto for _ in range(n))
    return (1 + maiores) / (n + 1)


def diferenca_entre_temporadas(tabela: pd.DataFrame, pistas: list, n: int = 10000, semente: int = 47) -> dict:
    """Com os dados de verdade: para cada pista, o quanto quem saiu difere da média
    do episódio muda entre temporadas mais do que o acaso? {pista: valor p}."""
    t = modelo.preparar(tabela, pistas)
    saiu = t[t.saiu == 1]
    return {c: round(float(_valor_p(saiu[c].to_numpy(), saiu.temporada.to_numpy(),
                                    np.random.default_rng(semente), n)), 3) for c in pistas}


def rodar(episodios: pd.DataFrame, rodadas: int = 100, semente: int = 3) -> pd.DataFrame:
    """episodios: uma linha por candidata, com temporada, episodio e participante."""
    base = episodios[["temporada", "episodio", "participante"]].reset_index(drop=True)
    grupos = list(base.groupby(["temporada", "episodio"]).indices.items())
    temporadas = sorted(base.temporada.unique())
    linhas = []
    for nome, (quantas, peso) in CENARIOS.items():
        rng, passou, notou = np.random.default_rng(semente), 0, 0
        for _ in range(rodadas):
            outras = set(rng.choice(temporadas, quantas, replace=False))
            pista = rng.standard_normal(len(base))
            d = base.assign(saiu=0, **{c: 0.0 for c in modelo.PISTAS})
            d["parte_episodio"] = pista
            dif, temp = [], []
            for (t, _e), i in grupos:
                chance = np.exp(pista[i] * (peso if t in outras else 1))
                saiu = i[rng.choice(len(i), p=chance / chance.sum())]
                d.loc[saiu, "saiu"] = 1
                dif.append(pista[saiu] - pista[i].mean())
                temp.append(t)
            previsto = modelo.prever_deixando_temporada_de_fora(d)[0]
            passou += avaliacao.avaliar(previsto, sorteios=2000)["aprovado"]
            notou += _valor_p(np.array(dif), np.array(temp), rng) < 0.05
        linhas.append({"cenario": nome, "modelo_aprovado": passou / rodadas,
                       "diferenca_notada": notou / rodadas})
    return pd.DataFrame(linhas)
