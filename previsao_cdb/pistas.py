"""
Pistas de cada candidata, tiradas só da fala (tarefa "Construir os dados").

Uma linha por candidata em cada episódio com nota. Atenção recebida:
  citacoes         vezes em que o nome é dito no episódio;
  parte_episodio   citacoes dividido pela soma das candidatas do episódio;
  parte_antes      média, nos episódios anteriores da temporada, da fatia dela
                   entre as citações de todo o elenco (vazia no primeiro episódio).
Só usa o episódio N e os anteriores. Sem forma confiável para o nome, fica vazio
("sem dado"), nunca zero.

Histórico no Flop:
  flops_antes      em quantos episódios anteriores da temporada ela esteve no Flop,
                   segundo o leitor (inclui episódios sem nota anteriores a algum com nota).
"""
import json

import pandas as pd

from previsao_cdb import citacoes, dados, leitor
from previsao_cdb.nomes import chave_busca


def contar(temporada: int, cortes: dict | None = None) -> dict:
    """{episodio: {participante: citações}} para todo o elenco e todos os vídeos da temporada.
    cortes: {(temporada, episodio): posição em palavras onde começa a prévia}."""
    indice, progresso = dados.ler_csv(dados.ARQ_INDICE), dados.ler_csv(dados.ARQ_PROGRESSO)
    transcricoes, grafias = dados.ler_transcricoes(), citacoes.ler_grafias()
    elenco = [n for n in sorted(set(progresso[progresso.temporada == temporada].participante))
              if chave_busca(n) not in citacoes.SEM_FORMA_CONFIAVEL]
    saida = {}
    for v in indice[indice.temporada == temporada].itertuples():
        if v.video_id in transcricoes:
            fala = citacoes.fala_do_episodio(transcricoes[v.video_id]["segmentos"])
            corte = (cortes or {}).get((temporada, v.ordem))
            if corte is not None:
                fala = " ".join(fala.split()[:corte])
            saida[v.ordem] = {n: len(citacoes.ocorrencias(fala, n, grafias.get((temporada, n), set())))
                              for n in elenco}
    return saida


def montar() -> pd.DataFrame:
    com_nota = dados.ler_csv(dados.INTERMEDIARIAS / "construcao_flop.csv")
    com_nota = set(zip(com_nota.temporada, com_nota.episodio))
    candidatas = {k: v for k, v in leitor.carregar().items() if k in com_nota}
    lidas = dados.ler_csv(dados.RAIZ / "references" / "flop_leitor.csv")
    lidas = lidas[lidas.pergunta == "no flop"]
    contagens = {t: contar(t) for t in sorted({t for t, _ in candidatas})}
    linhas = []
    for (t, e), lista in sorted(candidatas.items()):
        aqui = contagens[t][e]
        total = sum(aqui.get(n, 0) for n in lista)
        for nome in sorted(lista):
            antes = [c[nome] / sum(c.values()) for ep, c in contagens[t].items()
                     if ep < e and nome in c and sum(c.values())]
            linhas.append({
                "temporada": t, "episodio": e, "participante": nome,
                "flops_antes": int(((lidas.temporada == t) & (lidas.episodio < e)
                                    & (lidas.participante == nome)).sum()),
                "citacoes": aqui.get(nome),
                "parte_episodio": round(aqui[nome] / total, 4) if nome in aqui and total else None,
                "parte_antes": round(sum(antes) / len(antes), 4) if antes else None,
            })
    tabela = pd.DataFrame(linhas)
    tabela["citacoes"] = tabela.citacoes.astype("Int64")
    return tabela


def _saldos(candidatas: list, prova: str) -> dict:
    """Elogios menos críticas; quem errou o briefing fica abaixo de todas as outras
    (decisão 50). Sem comentário: vazio (o modelo usa a média do episódio)."""
    notas = {c["nome"]: c[prova] for c in candidatas}
    saldo = {n: None if x is None else x["elogios"] - x["criticas"] for n, x in notas.items()}
    erraram = {n for n, x in notas.items() if x is not None and x.get("briefing")}
    if erraram:
        outras = [v for n, v in saldo.items() if n not in erraram and v is not None]
        if not outras:
            saldo = {n: 0 for n in saldo}
        piso = min(outras, default=0) - 1
        saldo.update({n: piso for n in erraram})
    return saldo


def montar_segunda() -> pd.DataFrame:
    """As cinco pistas da segunda tentativa, uma linha por candidata NÃO salva.
    A prévia do episódio seguinte fica fora das citações."""
    caminho = dados.RAIZ / "references" / "leitura_notas.json"
    leitura = json.loads(caminho.read_text(encoding="utf-8"))
    cortes = {(v["temporada"], v["episodio"]): v["previa_palavra"] for v in leitura
              if v["previa_palavra"] is not None}
    lidas = dados.ler_csv(dados.RAIZ / "references" / "flop_leitor.csv")
    lidas = lidas[lidas.pergunta == "no flop"]
    contagens = {t: contar(t, cortes) for t in sorted({v["temporada"] for v in leitura})}
    linhas = []
    for v in sorted(leitura, key=lambda v: (v["temporada"], v["episodio"])):
        t, e = v["temporada"], v["episodio"]
        ativas = [c for c in v["candidatas"] if not c["salva"]]
        aqui = contagens[t][e]
        total = sum(aqui.get(c["nome"], 0) for c in ativas)
        principal, flop = _saldos(ativas, "principal"), _saldos(ativas, "flop")
        for nome in sorted(c["nome"] for c in ativas):
            antes = [c[nome] / sum(c.values()) for ep, c in contagens[t].items()
                     if ep < e and nome in c and sum(c.values())]
            linhas.append({
                "temporada": t, "episodio": e, "participante": nome,
                "parte_episodio": round(aqui[nome] / total, 4) if nome in aqui and total else None,
                "parte_antes": round(sum(antes) / len(antes), 4) if antes else None,
                "flops_antes": int(((lidas.temporada == t) & (lidas.episodio < e)
                                    & (lidas.participante == nome)).sum()),
                "saldo_principal": principal[nome], "saldo_flop": flop[nome],
            })
    return pd.DataFrame(linhas)
