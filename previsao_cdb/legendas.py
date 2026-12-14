"""
Funções para examinar as legendas: detectar marcações de quem fala, frases que
revelam a saída, a prévia do próximo episódio e pedaços faltando.
"""
import re
from collections import Counter

from previsao_cdb.nomes import normalizar

# Marcações entre colchetes que descrevem som, não quem fala. As descrições
# de som em minúscula ("[risadas]", "[participantes vibram]") já são
# descartadas por não começarem com maiúscula; aqui ficam as que começam.
MARCAS_DE_SOM = {"música", "aplausos", "risadas", "risos"}


def marcas_de_fala(segmentos: list) -> Counter:
    """Nomes entre colchetes que indicam quem fala ("[Edu] ...", "[Lidyanne ri]").
    Conta só marcações que começam com maiúscula e não são som ("[Música]")."""
    marcas = (m for s in segmentos for m in re.findall(r"\[([^\]]{1,25})\]", s[1]))
    return Counter(m for m in marcas if m[:1].isupper() and m.lower() not in MARCAS_DE_SOM)


def proporcao_com_marca(segmentos: list) -> float:
    """Fração dos segmentos com pelo menos uma marcação de quem fala."""
    com = sum(1 for s in segmentos if marcas_de_fala([s]))
    return com / len(segmentos) if segmentos else 0.0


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
