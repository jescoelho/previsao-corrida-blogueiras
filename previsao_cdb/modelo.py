"""
Primeira tentativa de modelo (decisão 49): regressão logística por episódio.

Cada candidata recebe uma pontuação (soma das pistas vezes um peso) e as
pontuações viram chances que somam 100% dentro do episódio. Os pesos são
aprendidos em seis temporadas e usados na que ficou de fora.
"""
import numpy as np
import pandas as pd

PISTAS = ["parte_episodio", "parte_antes", "flops_antes"]
CONTENCAO = 1.0


def preparar(tabela: pd.DataFrame) -> pd.DataFrame:
    """Cada pista vira a diferença para a média do episódio; sem dado vira zero (a média)."""
    saida = tabela.copy()
    media = saida.groupby(["temporada", "episodio"])[PISTAS].transform("mean")
    saida[PISTAS] = (saida[PISTAS].astype(float) - media).fillna(0.0)
    return saida


def _chances(x, peso):
    v = x @ peso
    e = np.exp(v - v.max())
    return e / e.sum()


def ajustar(episodios: list) -> np.ndarray:
    """episodios: [(x, y)], x = candidatas x pistas, y = 1 para quem saiu."""
    peso = np.zeros(episodios[0][0].shape[1])
    for _ in range(50):
        grad, hess = -CONTENCAO * peso, CONTENCAO * np.eye(len(peso))
        for x, y in episodios:
            p, n = _chances(x, peso), y.sum()
            grad += x.T @ (y - n * p)
            hess += n * (x.T @ (np.diag(p) - np.outer(p, p)) @ x)
        passo = np.linalg.solve(hess, grad)
        peso += passo
        if np.abs(passo).max() < 1e-8:
            break
    return peso


def prever_deixando_temporada_de_fora(tabela: pd.DataFrame):
    """Devolve a tabela com a coluna chance e os pesos de cada rodada."""
    t, pesos = preparar(tabela), {}
    t["chance"] = np.nan
    for fora in sorted(t.temporada.unique()):
        treino = t[t.temporada != fora]
        escala = treino[PISTAS].std().replace(0, 1).to_numpy()
        peso = ajustar([(g[PISTAS].to_numpy() / escala, g.saiu.to_numpy(float))
                        for _, g in treino.groupby(["temporada", "episodio"])])
        pesos[int(fora)] = dict(zip(PISTAS, peso.round(3).tolist()))
        for _, g in t[t.temporada == fora].groupby(["temporada", "episodio"]):
            t.loc[g.index, "chance"] = _chances(g[PISTAS].to_numpy() / escala, peso)
    return t, pesos
