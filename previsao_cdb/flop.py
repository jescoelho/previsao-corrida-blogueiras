"""
Quem está no Flop, só pela fala (tarefa "Construir os dados").

1. olhar só o que vem depois de 60% do vídeo (antes disso costuma ser o Flop anterior);
2. achar as frases de anúncio e anotar os nomes citados de 20 palavras antes
   até 12 depois de cada uma.
Frase de anúncio é qualquer palavra "flop" ou uma das formas de dizer o mesmo sem ela.
Essas formas foram escritas em 14/12/2026, depois de ver o resultado só com "flop".
"""
import re

from previsao_cdb import citacoes
from previsao_cdb.nomes import chave_busca

INICIO, ANTES, DEPOIS = 0.6, 20, 12
FRASES = [
    r"\bflop\w*",
    r"\bem risco\b",
    r"\bnao (?:esta|estao|ta|tao) salv[oa]s?\b",
    r"\bberlinda\b",
    r"\bpior(?:es)? (?:da semana|de hoje|do desafio)\b",
    r"\b(?:pode|podem) ser eliminad[oa]s?\b",
]


def no_flop(texto: str, elenco: list, temporada: int, grafias: dict) -> set:
    palavras = re.sub(r"[^a-z0-9]+", " ", texto).split()
    limpo = " ".join(palavras)
    trechos = []
    for m in re.finditer("|".join(FRASES), limpo):
        i = len(limpo[:m.start()].split())
        if i >= INICIO * len(palavras):
            fim = i + len(m.group().split())
            trechos.append(" ".join(palavras[max(i - ANTES, 0):fim + DEPOIS]))
    junto = " | ".join(trechos)
    return {nome for nome in elenco if chave_busca(nome) not in citacoes.SEM_FORMA_CONFIAVEL
            and citacoes.ocorrencias(junto, nome, grafias.get((temporada, nome), set()))}
