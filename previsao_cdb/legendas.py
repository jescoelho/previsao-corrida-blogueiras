"""
Funções para examinar as legendas: juntar o texto de um episódio, contar
menções a um nome, achar grafias parecidas e detectar marcações de quem fala.
"""
import difflib
import re
from collections import Counter

import numpy as np
import pandas as pd

from previsao_cdb.nomes import normalizar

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


# Palavras que marcam os anúncios de Flop, salvas e saída no fim do episódio.
PADRAO_ANUNCIOS = r"flop|salv|semana que vem|semifinal|sai hoje|deixa a corrida|é você"


def final_do_episodio(segmentos: list, fracao=0.85) -> list:
    """Segmentos do trecho final do episódio (a partir de `fracao` do total),
    onde ficam os resultados da prova principal e do Flop."""
    return segmentos[int(len(segmentos) * fracao):]


def sortear_amostra(episodios: pd.DataFrame, por_temporada=2, semente=24,
                    inteiras=(8,)) -> pd.DataFrame:
    """Sorteia `por_temporada` episódios de cada temporada (sem reposição, em
    ordem de temporada), com semente fixa. Temporadas em `inteiras` entram completas."""
    rng = np.random.default_rng(semente)
    partes = []
    for t, d in episodios.groupby("temporada"):
        if t in inteiras:
            partes.append(d)
        else:
            partes.append(d.iloc[sorted(rng.choice(len(d), por_temporada, replace=False))])
    return pd.concat(partes)


# Frases que podem revelar quem saiu. Escritas em 14/12/2026, antes da leitura
# dos trechos (texto sem acentos e em minúsculas).
FRASES_DE_SAIDA = re.compile(
    r"voces? (fica|ficam|continua|continuam|permanece)\b|(esta|ta|estao) (fora|eliminad)|"
    r"eliminad[ao]|se despede|despedida|deixa(r|ndo)? ([ao] )?(competicao|corrida|disputa)|"
    r"quem (sai|deixa|vai embora)|nao continua|chegou ao fim")


def _segundos(tempo: str) -> int:
    total = 0
    for parte in tempo.split(":"):
        total = total * 60 + int(parte)
    return total


def trechos_de_saida(segmentos: list, minutos_finais: int = 12) -> list[tuple[str, str]]:
    """(tempo, trecho) de cada frase de saída nos últimos minutos do vídeo, com o
    segmento anterior e o seguinte para dar contexto."""
    inicio = _segundos(segmentos[-1][0]) - minutos_finais * 60
    achados = []
    for i, (tempo, texto) in enumerate(segmentos):
        if _segundos(tempo) >= inicio and FRASES_DE_SAIDA.search(normalizar(texto)):
            vizinhos = segmentos[max(i - 1, 0):i + 2]
            achados.append((tempo, " ".join(s[1] for s in vizinhos)))
    return achados


def previa_do_proximo(segmentos: list) -> str:
    """Texto (normalizado) depois da última chamada de "próximo episódio", se ela
    estiver nos últimos 20% do vídeo; vazio se não houver."""
    completo = normalizar(" ".join(s[1] for s in segmentos))
    chamadas = [m for m in re.finditer("proximo episodio", completo) if m.start() > 0.8 * len(completo)]
    return completo[chamadas[-1].end():] if chamadas else ""


# Critérios de "legenda com pedaços faltando", escritos em 14/12/2026, antes de rodar.
MINUTOS_SEM_FALA = 5     # intervalo entre dois trechos com fala
FRACAO_DO_RITMO = 0.5    # palavras por minuto, contra a mediana da temporada


def maior_intervalo_sem_fala(segmentos: list) -> tuple:
    """(minutos, tempo em que começa) do maior intervalo sem fala. Marcas como
    [Música] não contam como fala."""
    falados = [_segundos(t) for t, texto in segmentos if re.sub(r"\[[^\]]*\]", "", texto).strip()]
    marcos = [0] + falados
    maior, inicio = max((b - a, a) for a, b in zip(marcos, marcos[1:]))
    return round(maior / 60, 1), f"{inicio // 60}:{inicio % 60:02d}"


def cita_flop(segmentos: list) -> bool:
    return "flop" in normalizar(" ".join(texto for _, texto in segmentos))
