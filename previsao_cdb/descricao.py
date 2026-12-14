"""
Descrição dos dados brutos (tarefa "Descrever os dados").

Junta os vídeos e a tabela da wiki por (temporada, episódio) e diz, para cada
um, o tamanho da legenda, se o episódio recebe nota (regras do documento de
entendimento do negócio) e quantas candidatas tem.

A contagem de candidatas usa a wiki, é provisória e só serve para descrever:
nada daqui entra no palpite (docs/decisoes.md, D38).
"""
import re

import pandas as pd

from previsao_cdb import dados, legendas
from previsao_cdb.wiki import EM_JOGO

CHAVE = ["temporada", "ordem"]


def _segundos(tempo: str) -> int:
    """Converte "m:ss" ou "h:mm:ss" em segundos."""
    total = 0
    for parte in tempo.split(":"):
        total = total * 60 + int(parte)
    return total


def videos(transcricoes: dict, indice: pd.DataFrame) -> pd.DataFrame:
    """Uma linha por vídeo, com o tamanho da legenda."""
    linhas = []
    for r in indice.itertuples():
        segs = transcricoes[r.video_id]["segmentos"]
        linhas.append({
            "temporada": r.temporada, "ordem": r.ordem, "titulo": r.titulo,
            "minutos": round(_segundos(segs[-1][0]) / 60, 1),
            "palavras": r.n_palavras,
            "marca_quem_fala": legendas.proporcao_com_marca(segs) > 0.1,
        })
    return pd.DataFrame(linhas)


def _situacao(titulo: str, prova: str, chave: tuple, resultados: list) -> tuple:
    """(recebe_nota, motivo) de um episódio que tem vídeo."""
    if re.search(r"(?<!SEMI)\bFINAL\b(?!ISTA)", titulo, re.IGNORECASE) and "SEMIFINAL" not in titulo.upper():
        return False, "final"
    if "REPESC" in titulo.upper() or prova.upper().startswith("REPESC"):
        return False, "repescagem"
    if chave in dados.SAIDA_DITA_NO_VIDEO:
        return False, "o vídeo revela quem saiu"
    if "ELIM" not in resultados:
        return False, "só desistência" if "DESIST" in resultados else "ninguém sai"
    if "FLOP" not in resultados:
        return True, "semifinal sem Flop" if "SEMIFINAL" in titulo.upper() else "sem Flop"
    return True, "saem duas" if resultados.count("ELIM") > 1 else "uma sai"


def episodios(vids: pd.DataFrame, progresso: pd.DataFrame) -> pd.DataFrame:
    """Uma linha por (temporada, episódio) presente nos vídeos ou na wiki."""
    wiki = {chave: g for chave, g in progresso.groupby(["temporada", "episodio"])}
    por_video = {(r.temporada, r.ordem): r for r in vids.itertuples()}
    linhas = []
    for chave in sorted(set(wiki) | set(por_video)):
        v, g = por_video.get(chave), wiki.get(chave)
        resultados = [] if g is None else list(g["resultado"])
        prova = "" if g is None else str(g["prova"].fillna("").iloc[0])
        recebe, motivo = (False, "sem vídeo") if v is None else _situacao(v.titulo, prova, chave, resultados)
        flop = "FLOP" in resultados
        candidatas = sum(r in ({"FLOP", "ELIM"} if flop else EM_JOGO - {"DESIST"}) for r in resultados)
        linhas.append({
            "temporada": chave[0], "ordem": chave[1],
            "tem_video": v is not None, "tem_wiki": g is not None,
            "palavras": None if v is None else v.palavras,
            "minutos": None if v is None else v.minutos,
            "recebe_nota": recebe, "motivo": motivo,
            "candidatas_wiki": candidatas if recebe else None,
            "saidas": resultados.count("ELIM"),
        })
    return pd.DataFrame(linhas).astype({"palavras": "Int64", "candidatas_wiki": "Int64"})


def valores_das_celulas(progresso: pd.DataFrame) -> pd.DataFrame:
    """Cada texto que aparece nas células de resultado da wiki e a categoria."""
    g = progresso.assign(texto_na_wiki=progresso["celula_wiki"].fillna(""))
    return (g.groupby(["resultado", "texto_na_wiki"]).size().rename("n").reset_index()
            .sort_values(["resultado", "n"], ascending=[True, False]))
