"""Critério de aprovação do modelo (decisão D21): escore de Brier contra o palpite aleatório.

O escore de Brier de um episódio mede o erro das probabilidades que o modelo deu às
candidatas à eliminação: para cada candidata, eleva ao quadrado a diferença entre a
probabilidade dada e o resultado (1 se foi a eliminada, 0 se não) e soma. Menor é melhor.
O palpite aleatório entre k candidatas tem Brier (k - 1) / k.
"""
import numpy as np
import pandas as pd


def brier(probabilidades, indice_eliminada: int) -> float:
    """Escore de Brier de um episódio (menor é melhor)."""
    p = np.asarray(probabilidades, dtype=float)
    alvo = np.zeros_like(p)
    alvo[indice_eliminada] = 1.0
    return float(((p - alvo) ** 2).sum())


def brier_do_sorteio(n_candidatas: int) -> float:
    """Brier de um palpite que dá a mesma probabilidade a todas as candidatas."""
    return (n_candidatas - 1) / n_candidatas


def teste_permutacao(episodios, n_sorteios=10000, semente=24):
    """Compara o Brier médio do modelo com o de um palpite aleatório.

    `episodios` é uma lista de pares (probabilidades das candidatas, índice da eliminada).
    Em cada sorteio, a eliminada de cada episódio é trocada por uma candidata escolhida ao
    acaso, e o Brier médio é recalculado. O p-valor é a fração dos sorteios em que o acaso
    fica tão bom quanto o modelo ou melhor (teste unilateral). Devolve (Brier médio, p-valor).
    """
    rng = np.random.default_rng(semente)
    observado = np.mean([brier(p, i) for p, i in episodios])
    sorteados = np.zeros(n_sorteios)
    for p, _ in episodios:
        p = np.asarray(p, dtype=float)
        # Brier do episódio se a eliminada fosse a candidata j: soma(p^2) - 2*p[j] + 1
        por_candidata = (p ** 2).sum() - 2 * p + 1
        sorteados += por_candidata[rng.integers(0, len(p), n_sorteios)]
    sorteados /= len(episodios)
    p_valor = (np.sum(sorteados <= observado) + 1) / (n_sorteios + 1)
    return float(observado), float(p_valor)


def simular_poder(candidatas, forcas=(0, 0.3, 0.6, 0.9, 1.2), repeticoes=400,
                  n_sorteios=1000, alfa=0.05, semente=24):
    """Quantas vezes um modelo de qualidade conhecida seria aprovado pelo critério.

    Para cada episódio, as candidatas recebem notas aleatórias e a eliminada de verdade
    ganha um bônus (a "força" do sinal); as probabilidades são a normalização exponencial
    das notas. Força 0 é um modelo sem nenhuma informação (deve ser aprovado em ~5%).
    """
    rng = np.random.default_rng(semente)
    candidatas = list(candidatas)
    linhas = []
    for forca in forcas:
        aprovados, acertos = 0, 0
        for _ in range(repeticoes):
            episodios = []
            for k in candidatas:
                nota = rng.normal(size=k)
                nota[0] += forca  # a candidata 0 é a eliminada de verdade
                p = np.exp(nota - nota.max())
                p /= p.sum()
                episodios.append((p, 0))
                acertos += int(p.argmax() == 0)
            _, p_valor = teste_permutacao(episodios, n_sorteios, int(rng.integers(1 << 30)))
            aprovados += p_valor <= alfa
        linhas.append({
            "acerto real do modelo simulado": acertos / (repeticoes * len(candidatas)),
            "aprovado pelo critério": aprovados / repeticoes,
        })
    return pd.DataFrame(linhas, index=pd.Index(forcas, name="força do sinal"))
