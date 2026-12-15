"""
Contagem de quantas vezes cada candidata é citada (tarefa "Explorar os dados").

Não usa quem saiu: a wiki entra só para dizer quem estava no Flop (decisões 44 e 45).
"""
import difflib
import re
from collections import Counter

import pandas as pd

from previsao_cdb import dados
from previsao_cdb.nomes import GRAFIAS_VISTAS, chave_busca, normalizar
from previsao_cdb.wiki import EM_JOGO

# Nome que não dá para separar de uma palavra comum (decisão 9): fica sem dado.
SEM_FORMA_CONFIAVEL = {"ella"}

# Limite escrito em 14/12/2026, antes de rodar.
POUCAS_CITACOES = 3


def candidatas(progresso: pd.DataFrame, temporada: int, episodio: int) -> list:
    """Quem estava no Flop; sem Flop, todas que ainda competiam."""
    g = progresso[(progresso.temporada == temporada) & (progresso.episodio == episodio)]
    if (g.resultado == "FLOP").any():
        return list(g[g.resultado.isin(["FLOP", "ELIM"])].participante)
    return list(g[g.resultado.isin(EM_JOGO - {"DESIST"})].participante)


def fala_do_episodio(segmentos: list) -> str:
    """Texto normalizado do vídeo inteiro, com a prévia do próximo episódio
    (decisão 46), sem o que vem entre colchetes: nas temporadas 3 e 4 é o rótulo
    de quem fala ("[Elay]"), que não é citação (decisão 10)."""
    return normalizar(" ".join(re.sub(r"\[[^\]]*\]", " ", texto) for _, texto in segmentos))


def formas(nome: str, extras: set | None = None) -> set:
    chave = chave_busca(nome)
    if extras is None:
        return {chave, GRAFIAS_VISTAS.get(chave, chave)}
    return {chave} | extras


def ocorrencias(texto: str, nome: str, extras: set | None = None) -> list:
    padrao = "|".join(sorted(map(re.escape, formas(nome, extras))))
    return list(re.finditer(rf"\b(?:{padrao})\b", texto))


def tabela(transcricoes: dict, indice: pd.DataFrame, progresso: pd.DataFrame,
           descricao: pd.DataFrame, grafias: dict | None = None) -> pd.DataFrame:
    """Uma linha por candidata em cada episódio das temporadas 1 a 7 que recebe nota.

    Sem `grafias`, procura o primeiro nome e as grafias da comparação de legendas
    (é o que a exploração mede). Com `grafias` ({(temporada, participante): formas},
    a lista da preparação), procura o primeiro nome e essas formas, e quem não é
    achada fica sem dado, nunca zero (decisão 9)."""
    com_nota = descricao[(descricao.recebe_nota.astype(str) == "True") & (descricao.temporada <= 7)]
    linhas = []
    for r in com_nota.merge(indice[["temporada", "ordem", "video_id"]], on=["temporada", "ordem"]).itertuples():
        texto = fala_do_episodio(transcricoes[r.video_id]["segmentos"])
        palavras = len(texto.split())
        for nome in candidatas(progresso, r.temporada, r.ordem):
            extras = None if grafias is None else grafias.get((r.temporada, nome), set())
            n = None if chave_busca(nome) in SEM_FORMA_CONFIAVEL else len(ocorrencias(texto, nome, extras))
            if grafias is not None and n == 0:
                n = None
            linhas.append({"temporada": r.temporada, "episodio": r.ordem, "participante": nome,
                           "citacoes": n, "palavras_no_episodio": palavras,
                           "por_10_mil_palavras": None if n is None else round(n * 10000 / palavras, 1)})
    return pd.DataFrame(linhas).astype({"citacoes": "Int64"})


def palavras_parecidas(texto: str, nome: str, quantas: int = 2) -> str:
    """As palavras da fala mais frequentes entre as escritas de forma parecida com o
    nome: pistas de grafia faltando. São só sugestões; não entram na contagem."""
    frequencia = Counter(re.findall(r"[a-z]+", texto))
    parecidas = difflib.get_close_matches(chave_busca(nome), list(frequencia), n=8, cutoff=0.75)
    melhores = sorted(parecidas, key=lambda p: -frequencia[p])[:quantas]
    return ", ".join(f"{p} ({frequencia[p]})" for p in melhores)


def ler_grafias() -> dict:
    """{(temporada, participante): formas} para buscar na fala: as aprovadas em
    references/grafias_nomes.csv e, se o arquivo local existir, o nome que a pessoa
    usava na época (decisão 8), que não vai para o GitHub."""
    lista = dados.ler_csv(dados.RAIZ / "references" / "grafias_nomes.csv")
    lista = lista[lista.entra == "sim"][["temporada", "participante", "forma"]]
    local = dados.RAIZ / "data" / "raw" / "nomes_anteriores.csv"
    if local.exists():
        lista = pd.concat([lista, pd.read_csv(local)])
    return {chave: set(g.forma) for chave, g in lista.groupby(["temporada", "participante"])}
