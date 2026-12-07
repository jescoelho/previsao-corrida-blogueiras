"""
Linha de base: quão bem dá para prever a eliminação só com o histórico
de desempenho (wiki), antes de usar as transcrições.

Validação: deixa uma temporada de fora por vez (leave-one-season-out).
O modelo treina nas outras temporadas e ranqueia as participantes de cada
episódio da temporada de teste pela probabilidade de sair.

Métricas, só em episódios que tiveram eliminação:
  top-1: a mais provável foi eliminada
  top-2: alguma eliminada estava entre as 2 mais prováveis
Empates no ranking são desfeitos ao acaso (média de várias sorteios),
para nenhum método ganhar ponto por sorte na ordem das linhas.

Saída: reports/baseline_resultados.csv e um resumo no terminal.
Uso (na raiz do projeto): python -m src.baseline
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

RAIZ = Path(__file__).resolve().parents[1]
BASE = RAIZ / "data" / "processed" / "base_treino.csv"
SAIDA = RAIZ / "reports" / "baseline_resultados.csv"

HISTORICO = ["flops_ant", "vitorias_ant", "bons_ant", "salvas_ant", "ruins_ant",
             "flop_ep_anterior", "eps_disputados", "n_em_jogo"]
COM_FLOP = HISTORICO + ["no_flop"]
SORTEIOS = 500
rng = np.random.default_rng(42)


def acertos(scores: np.ndarray, alvo: np.ndarray) -> tuple[float, float]:
    """Top-1 e top-2 esperados, desfazendo empates ao acaso."""
    t1 = t2 = 0.0
    for _ in range(SORTEIOS):
        ordem = np.lexsort((rng.random(len(scores)), -scores))
        t1 += alvo[ordem[0]]
        t2 += alvo[ordem[:2]].max()
    return t1 / SORTEIOS, t2 / SORTEIOS


def heuristica(df: pd.DataFrame) -> np.ndarray:
    """Regra de bolso: quem está no Flop e acumula mais Flops sai."""
    return df["no_flop"] * 100 + df["flops_ant"] * 10 + df["ruins_ant"] - df["vitorias_ant"] * 0.1


def avaliar(base: pd.DataFrame) -> pd.DataFrame:
    linhas = []
    for temporada in sorted(base["temporada"].unique()):
        treino = base[base["temporada"] != temporada]
        teste = base[base["temporada"] == temporada]
        modelos = {}
        for nome, cols in [("logistica_historico", HISTORICO), ("logistica_com_flop", COM_FLOP)]:
            m = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=1000))
            m.fit(treino[cols], treino["eliminada"])
            modelos[nome] = (m, cols)
        for ep, g in teste.groupby("episodio"):
            if g["eliminada"].sum() == 0:
                continue
            alvo = g["eliminada"].to_numpy()
            scores = {
                "aleatorio": np.zeros(len(g)),
                "aleatorio_entre_flop": g["no_flop"].to_numpy().astype(float),
                "heuristica_flop": heuristica(g).to_numpy(),
            }
            for nome, (m, cols) in modelos.items():
                scores[nome] = m.predict_proba(g[cols])[:, 1]
            for metodo, s in scores.items():
                t1, t2 = acertos(s, alvo)
                linhas.append({"temporada": temporada, "episodio": ep, "n_em_jogo": len(g),
                               "teve_flop": int(g["no_flop"].sum() > 0),
                               "metodo": metodo, "top1": t1, "top2": t2})
    return pd.DataFrame(linhas)


if __name__ == "__main__":
    base = pd.read_csv(BASE, sep=";")
    res = avaliar(base)
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    res.to_csv(SAIDA, sep=";", index=False, encoding="utf-8-sig")

    ordem = ["aleatorio", "aleatorio_entre_flop", "heuristica_flop",
             "logistica_historico", "logistica_com_flop"]
    n_eps = res.groupby("metodo").size().iloc[0]
    print(f"Episódios avaliados: {n_eps}\n")
    print("Geral (média por episódio):")
    print((res.groupby("metodo")[["top1", "top2"]].mean().loc[ordem] * 100).round(1).to_string())
    res["fase"] = np.where(res["episodio"] <= 3, "eps 1-3", "eps 4+")
    print("\nTop-1 por fase da temporada:")
    print((res.pivot_table(index="metodo", columns="fase", values="top1") .loc[ordem] * 100).round(1).to_string())
    print("\nTop-1 por temporada de teste:")
    print((res.pivot_table(index="metodo", columns="temporada", values="top1").loc[ordem] * 100).round(0).to_string())
