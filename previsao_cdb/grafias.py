"""
Como a legenda escreve cada participante (tarefa "Limpar os dados", decisões 9 e 41).

O programa sugere palavras parecidas com cada nome e sorteia trechos para leitura.
Quem lê responde "sim" ou "não" em references/grafias_trechos.csv, que guarda só o
vídeo e a posição da palavra, sem o texto da legenda.
"""
import difflib
import random
import re

import pandas as pd

from previsao_cdb.citacoes import fala_do_episodio
from previsao_cdb.nomes import chave_busca

SEMENTE = 47
TRECHOS_POR_FORMA = 10
MINIMO_DA_PARTICIPANTE = 0.8  # 8 de cada 10 (decisão 9)


def fala_por_video(transcricoes: dict, indice: pd.DataFrame, temporada: int) -> dict:
    videos = indice[indice.temporada == temporada].sort_values("ordem").video_id
    return {v: fala_do_episodio(transcricoes[v]["segmentos"]) for v in videos}


def sugestoes(falas: dict, nome: str, quantas: int = 8) -> list:
    """Palavras da temporada escritas de forma parecida com o nome. Apelidos que não
    se parecem com o nome não saem daqui: são anotados por quem conhece o programa."""
    vocabulario = sorted({p for texto in falas.values() for p in re.findall(r"[a-z]+", texto)})
    return difflib.get_close_matches(chave_busca(nome), vocabulario, n=quantas, cutoff=0.75)


def amostra(falas: dict, forma: str) -> list:
    """Até dez ocorrências sorteadas: (vídeo, número da palavra, trecho)."""
    achados = [(v, m.start()) for v, texto in falas.items()
               for m in re.finditer(rf"\b{re.escape(forma)}\b", texto)]
    sorteio = random.Random(SEMENTE).sample(range(len(achados)), min(TRECHOS_POR_FORMA, len(achados)))
    saida = []
    for i in sorted(sorteio):
        video, inicio = achados[i]
        antes, depois = falas[video][:inicio].split(), falas[video][inicio:].split()
        saida.append((video, len(antes), " ".join(antes[-7:] + ["*" + depois[0] + "*"] + depois[1:7])))
    return saida


def resumir(trechos: pd.DataFrame) -> pd.DataFrame:
    """Uma linha por forma, com a regra de 8 em cada 10 aplicada."""
    chaves = ["temporada", "participante", "forma", "origem"]
    r = trechos.groupby(chaves, sort=False).e_a_participante.agg(
        trechos_lidos="size", da_participante=lambda s: int((s == "sim").sum())).reset_index()
    passou = r.da_participante / r.trechos_lidos >= MINIMO_DA_PARTICIPANTE
    return r.assign(entra=passou.map({True: "sim", False: "não"}))
