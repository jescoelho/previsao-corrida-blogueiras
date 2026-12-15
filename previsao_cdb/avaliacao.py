"""
Nota do modelo (decisão 21): escore de Brier por episódio contra o palpite por
igual, com teste de permutação.
"""
import numpy as np
import pandas as pd

SORTEIOS, SEMENTE = 100_000, 47


def avaliar(tabela: pd.DataFrame, sorteios: int = SORTEIOS) -> dict:
    """tabela: uma linha por candidata, com temporada, episodio, saiu (0/1) e chance."""
    grupos = [g for _, g in tabela.groupby(["temporada", "episodio"])]
    assert all(g.saiu.sum() == 1 for g in grupos), "cada episódio precisa de uma eliminada"
    observado = np.array([((g.chance - g.saiu) ** 2).sum() for g in grupos])
    igual = np.array([(len(g) - 1) / len(g) for g in grupos])
    sorteio, soma = np.random.default_rng(SEMENTE), np.zeros(sorteios)
    for g in grupos:
        p = g.chance.to_numpy(float)
        por_escolha = (p ** 2).sum() - 2 * p + 1      # Brier se a saída fosse cada candidata
        soma += por_escolha[sorteio.integers(len(p), size=sorteios)]
    valor_p = (1 + (soma / len(grupos) <= observado.mean()).sum()) / (1 + sorteios)
    return {"episodios": len(grupos), "brier_modelo": float(observado.mean()),
            "brier_igual": float(igual.mean()), "valor_p": float(valor_p),
            "aprovado": bool(observado.mean() < igual.mean() and valor_p < 0.05)}
