"""
Leitura dos dados do projeto.

Concentra os caminhos de arquivo e as funções de leitura, para que scripts e
notebooks leiam os dados sempre do mesmo jeito.

Arquivos brutos (data/raw/), coletados como descrito em references/coleta.md:
  cdb_transcricoes_raw.json  legendas dos episódios no YouTube (não vai para o GitHub)
  cdb_transcricoes_novas_*.json  episódios coletados depois (também não vão)
  cdb_progresso_wiki.json    tabelas de progresso da wiki de fãs (CC BY-SA)
"""
import json
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
BRUTOS = RAIZ / "data" / "raw"
PROCESSADOS = RAIZ / "data" / "processed"
INTERMEDIARIAS = RAIZ / "data" / "interim"

ARQ_TRANSCRICOES = BRUTOS / "cdb_transcricoes_raw.json"
ARQ_WIKI = BRUTOS / "cdb_progresso_wiki.json"
ARQ_INDICE = PROCESSADOS / "indice_episodios.csv"
ARQ_PROGRESSO = PROCESSADOS / "progresso_wiki_longo.csv"
ARQ_ELIMINACOES = PROCESSADOS / "eliminacoes.csv"
ARQ_BASE = PROCESSADOS / "base_treino.csv"

# Padrão dos CSVs do projeto: separador ";" e UTF-8 com BOM, para abrir
# certo no Excel em português.
CSV = {"sep": ";", "encoding": "utf-8-sig"}


def ler_transcricoes() -> dict:
    """Legendas por vídeo: {video_id: {"titulo": str, "segmentos": [[tempo, texto], ...]}}.

    Lê a coleta original e, se houver, os arquivos de episódios novos. Um vídeo
    que já está na coleta original nunca é substituído."""
    videos = {}
    for arquivo in [ARQ_TRANSCRICOES, *sorted(BRUTOS.glob("cdb_transcricoes_novas_*.json"))]:
        for e in json.loads(arquivo.read_text(encoding="utf-8"))["episodios"]:
            videos.setdefault(e["vid"], e)
    return videos


def ler_wiki() -> dict:
    """Tabelas de progresso da wiki: {"1": linhas, ..., "8": linhas}.

    Em cada tabela, a linha 0 é o cabeçalho, a linha 1 traz o nome das provas
    e as demais são uma participante cada, com o resultado por episódio a
    partir da coluna 5."""
    return json.loads(ARQ_WIKI.read_text(encoding="utf-8"))["temporadas"]


def ler_csv(caminho: Path) -> pd.DataFrame:
    return pd.read_csv(caminho, **CSV)


def salvar_csv(tabela: pd.DataFrame, caminho: Path) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    tabela.to_csv(caminho, index=False, **CSV)


def textos_por_episodio(transcricoes: dict, indice: pd.DataFrame) -> dict:
    """{(temporada, episodio): lista de segmentos} usando o índice de episódios."""
    return {(r.temporada, r.ordem): transcricoes[r.video_id]["segmentos"]
            for r in indice.itertuples()}


# Episódios em que o próprio vídeo revela quem saiu. Ficam fora da avaliação,
# porque neles a resposta está na entrada do modelo (docs/decisoes.md, D15).
SAIDA_DITA_NO_VIDEO = {
    (6, 5): "saída dita no próprio episódio",
    (8, 6): "saída dita no próprio episódio",
    (1, 4): "resultado do Flop anunciado no vídeo ('foi a Renata... você fica'); achado na 2.4",
    # Semifinais sem Flop que revelam as finalistas no próprio vídeo (decidido na 2.4).
    # Ficam fora: T5 ep. 8, T6 ep. 9 e T7 ep. 7 cortam o nome ("é você") e continuam.
    (3, 8): "semifinal sem Flop: o vídeo revela as finalistas",
    (4, 8): "semifinal sem Flop: o vídeo revela as finalistas",
    (6, 10): "semifinal sem Flop: o vídeo revela as finalistas",
    (7, 8): "semifinal sem Flop: o vídeo revela as finalistas",
}
