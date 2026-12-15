"""
Quem está no Flop, lido por um assistente de IA (tarefa "Construir os dados", decisão 48).

preparar() monta um arquivo por episódio, só com o elenco da temporada e a fala
daquele vídeo; o assistente recebe os arquivos com o roteiro de
references/roteiro_leitor_flop.md. trocar_nomes() serve ao teste que embaralha o
elenco na fala. carregar() lê as respostas guardadas em references/flop_leitor.csv.
"""
import random
import re
import textwrap
from pathlib import Path

from previsao_cdb import citacoes, dados
from previsao_cdb.nomes import chave_busca


def trocar_nomes(fala: str, temporada: int, elenco: list, grafias: dict, semente: int):
    """(fala com os nomes embaralhados, {nome original: nome que passou a aparecer})."""
    nomes = [n for n in elenco if chave_busca(n) not in citacoes.SEM_FORMA_CONFIAVEL]
    sorteio, alvo = random.Random(semente), list(nomes)
    while any(a == b for a, b in zip(nomes, alvo)):
        alvo = list(nomes)
        sorteio.shuffle(alvo)
    troca = dict(zip(nomes, alvo))
    formas = {f: chave_busca(troca[n]) for n in nomes
              for f in citacoes.formas(n, grafias.get((temporada, n), set()))}
    padrao = r"\b(?:" + "|".join(sorted(map(re.escape, formas), key=len, reverse=True)) + r")\b"
    return re.sub(padrao, lambda m: formas[m.group()], fala), troca


def preparar(temporada: int, episodio: int, arquivo: Path, semente_troca: int | None = None):
    """Grava a entrada do assistente para um episódio. Devolve a troca de nomes, se houver."""
    indice, progresso = dados.ler_csv(dados.ARQ_INDICE), dados.ler_csv(dados.ARQ_PROGRESSO)
    grafias = citacoes.ler_grafias()
    video = indice[(indice.temporada == temporada) & (indice.ordem == episodio)].video_id.iloc[0]
    elenco = sorted(set(progresso[progresso.temporada == temporada].participante))
    fala = citacoes.fala_do_episodio(dados.ler_transcricoes()[video]["segmentos"])
    troca = None
    if semente_troca is not None:
        fala, troca = trocar_nomes(fala, temporada, elenco, grafias, semente_troca)
    cabecalho = "ELENCO DA TEMPORADA (nome oficial: como a legenda pode escrever)\n" + "".join(
        f"- {n}: {', '.join(sorted(citacoes.formas(n, grafias.get((temporada, n), set()))))}\n"
        for n in elenco)
    arquivo.write_text(cabecalho + "\nFALA DO VÍDEO (legenda automática)\n"
                       + textwrap.fill(fala, 200), encoding="utf-8")
    return troca


def carregar() -> dict:
    """{(temporada, episodio): candidatas segundo o assistente (quem está no Flop ou,
    sem Flop, quem ainda compete)}."""
    t = dados.ler_csv(dados.RAIZ / "references" / "flop_leitor.csv")
    return {chave: set(g.participante.dropna()) for chave, g in t.groupby(["temporada", "episodio"])}
