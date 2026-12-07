"""
Funções para examinar as legendas: juntar o texto de um episódio, contar
menções a um nome, achar grafias parecidas e detectar marcações de quem fala.
"""
import difflib
import re
from collections import Counter

from src.nomes import normalizar

# Marcações entre colchetes que descrevem som, não quem fala. As descrições
# de som em minúscula ("[risadas]", "[participantes vibram]") já são
# descartadas por não começarem com maiúscula; aqui ficam as que começam.
MARCAS_DE_SOM = {"música", "aplausos", "risadas", "risos"}


def texto(segmentos: list) -> str:
    """Texto corrido do episódio, normalizado (minúsculas, sem acento)."""
    return normalizar(" ".join(s[1] for s in segmentos))


def contar(texto_normalizado: str, chaves: list) -> int:
    """Quantas vezes alguma das chaves aparece como palavra inteira."""
    return sum(len(re.findall(rf"\b{re.escape(c)}\b", texto_normalizado)) for c in chaves)


def frequencia_palavras(textos: list) -> Counter:
    """Contagem de cada palavra num conjunto de textos já normalizados."""
    return Counter(p for t in textos for p in re.findall(r"\w+", t))


def grafias_parecidas(chave: str, frequencia: Counter, similaridade=0.6, minimo=3) -> list:
    """Palavras do texto parecidas com a chave (razão de similaridade do
    difflib >= `similaridade`) que aparecem pelo menos `minimo` vezes.
    Servem de candidatas a grafia alternativa; não são validadas."""
    candidatas = [(p, n) for p, n in frequencia.items()
                  if n >= minimo and p != chave
                  and difflib.SequenceMatcher(None, chave, p).ratio() >= similaridade]
    return sorted(candidatas, key=lambda x: -x[1])


def marcas_de_fala(segmentos: list) -> Counter:
    """Nomes entre colchetes que indicam quem fala ("[Edu] ...", "[Lidyanne ri]").
    Conta só marcações que começam com maiúscula e não são som ("[Música]")."""
    marcas = (m for s in segmentos for m in re.findall(r"\[([^\]]{1,25})\]", s[1]))
    return Counter(m for m in marcas if m[:1].isupper() and m.lower() not in MARCAS_DE_SOM)


def proporcao_com_marca(segmentos: list) -> float:
    """Fração dos segmentos com pelo menos uma marcação de quem fala."""
    com = sum(1 for s in segmentos if marcas_de_fala([s]))
    return com / len(segmentos) if segmentos else 0.0


def trechos(segmentos: list, padrao: str, janela=1, limite=300) -> list:
    """Trechos em volta de cada segmento onde o padrão (regex) aparece."""
    exp = re.compile(padrao, re.IGNORECASE)
    saida = []
    for i, (tempo, txt) in enumerate(segmentos):
        if exp.search(txt):
            junto = " ".join(s[1] for s in segmentos[max(0, i - janela): i + janela + 1])
            saida.append((tempo, junto[:limite]))
    return saida
