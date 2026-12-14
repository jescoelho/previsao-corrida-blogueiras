"""
Descrição dos dados brutos (tarefa 2.2 do CRISP-DM): volume e estrutura das
legendas por episódio e valores que aparecem nas células da tabela da wiki.
"""
import re
from collections import Counter

import pandas as pd

from previsao_cdb import legendas
from previsao_cdb.wiki import resultado_base

MARCAS_DE_SOM = {"música", "aplausos", "risadas", "risos"}


def _segundos(tempo: str) -> int:
    """Converte "m:ss" ou "h:mm:ss" em segundos."""
    partes = [int(p) for p in tempo.split(":")]
    return partes[0] * 3600 + partes[1] * 60 + partes[2] if len(partes) == 3 else partes[0] * 60 + partes[1]


def legendas_por_episodio(transcricoes: dict, indice: pd.DataFrame) -> pd.DataFrame:
    """Uma linha por vídeo: tamanho e estrutura da legenda.

    Palavras são contadas como no índice de episódios (texto separado por
    espaços), para os números baterem com `indice_episodios.csv`."""
    linhas = []
    for r in indice.itertuples():
        segs = transcricoes[r.video_id]["segmentos"]
        segundos = _segundos(segs[-1][0])
        marcas = Counter(m for _, t in segs for m in re.findall(r"\[([^\]]{1,40})\]", t))
        linhas.append({
            "temporada": r.temporada, "ordem": r.ordem,
            "n_segmentos": len(segs), "n_palavras": r.n_palavras,
            "duracao_min": round(segundos / 60, 1),
            "palavras_por_min": round(r.n_palavras / (segundos / 60), 1),
            "palavras_por_segmento": round(r.n_palavras / len(segs), 1),
            "segmentos_com_marca_de_fala": round(legendas.proporcao_com_marca(segs), 2),
            "marcas_de_som": sum(v for k, v in marcas.items() if k.lower() in MARCAS_DE_SOM),
        })
    return pd.DataFrame(linhas)


def valores_das_celulas(progresso: pd.DataFrame) -> pd.DataFrame:
    """Cada texto que aparece nas células de resultado da wiki, com a
    categoria em que o projeto o transforma e quantas vezes aparece."""
    contagem = progresso["celula_wiki"].fillna("").value_counts().rename_axis("texto_na_wiki").reset_index(name="n")
    contagem["categoria"] = contagem["texto_na_wiki"].map(resultado_base)
    return contagem.sort_values(["categoria", "n"], ascending=[True, False]).reset_index(drop=True)
