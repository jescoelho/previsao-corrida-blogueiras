"""
Monta a base de treino: uma linha por participante por episódio.

Fonte: tabela de progresso da Wiki Corrida das Blogueiras (Fandom, CC BY-SA),
salva em data/raw/cdb_progresso_wiki.json.

Regra contra vazamento: as variáveis de histórico de um episódio N usam só
os episódios 1..N-1. A única informação do próprio episódio N é quem foi
para o Flop, que é revelado no fim do episódio N, antes do anúncio da
eliminação (que só acontece no começo do N+1).

Saída: data/processed/base_treino.csv
Uso (na raiz do projeto): python -m previsao_cdb.montar_base
"""
import json
from pathlib import Path

import pandas as pd

from previsao_cdb.nomes import limpar_nome
from previsao_cdb.wiki import EM_JOGO, resultado_base

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "data" / "raw" / "cdb_progresso_wiki.json"
SAIDA = RAIZ / "data" / "processed" / "base_treino.csv"


def montar() -> pd.DataFrame:
    dados = json.loads(ENTRADA.read_text(encoding="utf-8"))["temporadas"]
    linhas = []
    for temporada, tabela in dados.items():
        cabecalho, provas, participantes = tabela[0], tabela[1], tabela[2:]
        n_eps = sum(h.startswith("Ep.") for h in cabecalho)
        if provas and provas[0] == "Foto":
            provas = provas[1:]
        for p in participantes:
            nome = limpar_nome(p[1])
            celulas = (p[5:] + [""] * n_eps)[:n_eps]
            res = [resultado_base(c) for c in celulas]
            hist = {"FLOP": 0, "VENCEU": 0, "BOM": 0, "SALVA": 0, "RUIM": 0}
            for ep in range(1, n_eps + 1):
                r = res[ep - 1]
                if r in EM_JOGO:
                    anterior = res[ep - 2] if ep > 1 else "NENHUM"
                    linhas.append({
                        "temporada": int(temporada),
                        "episodio": ep,
                        "prova": provas[ep - 1] if ep - 1 < len(provas) else "",
                        "participante": nome,
                        # histórico até o episódio anterior (sem vazamento)
                        "flops_ant": hist["FLOP"],
                        "vitorias_ant": hist["VENCEU"],
                        "bons_ant": hist["BOM"],
                        "salvas_ant": hist["SALVA"],
                        "ruins_ant": hist["RUIM"],
                        "flop_ep_anterior": int(anterior == "FLOP"),
                        # informação disponível no fim do episódio N
                        "no_flop": int(r in {"FLOP", "ELIM", "DESIST"}),
                        # alvo
                        "eliminada": int(r == "ELIM"),
                        "resultado_wiki": r,
                    })
                # quem volta pela repescagem segue com o histórico acumulado
                if r in hist:
                    hist[r] += 1
                if r == "ELIM":
                    hist["FLOP"] += 1  # perder o Flop também é ter ido ao Flop
    base = pd.DataFrame(linhas)

    # Em episódios sem Flop (semifinais e maratonas), a wiki marca só ELIM.
    # Nesses casos, ELIM não significa "esteve no Flop"; zerar evita vazamento.
    teve_flop = base.assign(f=base["resultado_wiki"].isin(["FLOP", "DESIST"])) \
        .groupby(["temporada", "episodio"])["f"].transform("any")
    base.loc[~teve_flop, "no_flop"] = 0

    # contexto do episódio
    grupo = base.groupby(["temporada", "episodio"])
    base["n_em_jogo"] = grupo["participante"].transform("count")
    base["n_no_flop"] = grupo["no_flop"].transform("sum")
    base["n_eliminadas_ep"] = grupo["eliminada"].transform("sum")
    base["eps_disputados"] = base["flops_ant"] + base["vitorias_ant"] + base["bons_ant"] \
        + base["salvas_ant"] + base["ruins_ant"]
    return base


if __name__ == "__main__":
    base = montar()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    base.to_csv(SAIDA, sep=";", index=False, encoding="utf-8-sig")
    eps = base.groupby(["temporada", "episodio"])["n_eliminadas_ep"].first()
    print(f"{len(base)} linhas | {len(eps)} episódios | "
          f"{(eps > 0).sum()} com eliminação | {int(base['eliminada'].sum())} eliminações")
