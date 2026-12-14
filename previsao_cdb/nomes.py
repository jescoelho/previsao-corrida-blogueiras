"""
Nomes das participantes: limpeza dos nomes da wiki e normalização de texto
para busca nas legendas.
"""
import re
import unicodedata

# Nomes que a separação automática não resolve sozinha.
CORRECOES_NOME = {"Mhanuelacom H": "Mhanuela com H", "Da Cota Monteiro": "DaCota Monteiro"}

# Chave de busca quando a primeira palavra do nome não serve.
CHAVE_ESPECIAL = {"Fada do Sonho": "fada", "Paizinhodos Looks": "paizinho",
                  "Mhanuela com H": "mhanuela"}


def limpar_nome(nome: str) -> str:
    """A wiki cola as palavras do nome ("JuBarbosa"); separa onde uma
    minúscula é seguida de maiúscula ("Ju Barbosa")."""
    nome = re.sub(r"(?<=[a-zà-ÿ])(?=[A-ZÀ-Þ])", " ", nome)
    nome = re.sub(r"\s+", " ", nome).strip()
    return CORRECOES_NOME.get(nome, nome)


def normalizar(texto: str) -> str:
    """Minúsculas e sem acentos: "Nathália" -> "nathalia"."""
    sem_acento = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")


def chave_busca(nome: str) -> str:
    """Palavra usada para achar a participante no texto: em geral, o primeiro
    nome normalizado ("Nathália Mattis" -> "nathalia")."""
    return CHAVE_ESPECIAL.get(nome, normalizar(nome.split()[0]))


# Grafias que a legenda automática usou no lugar do nome, vistas na comparação
# com a legenda feita por pessoas (quatro vídeos, T3 e T4). Provisórias: servem
# só para essa medida. A lista de busca é montada na preparação (decisão 41).
GRAFIAS_VISTAS = {"lidyanne": "lidiane", "nathalia": "natalia", "weel": "well",
                  "lye": "lie", "isabela": "isabella", "dacota": "dakota",
                  "erick": "eric", "jahde": "jade", "elay": "elain"}


def acertos_da_automatica(contagens: dict) -> list[dict]:
    """Uma linha por vídeo e nome, a partir do arquivo gerado por
    coleta/extrair_nomes_youtube.js: quantas vezes o nome foi dito, quantas a
    automática escreveu igual e quantas com a grafia de GRAFIAS_VISTAS."""
    linhas = []
    for video in contagens["videos"]:
        for nome, c in video["nomes"].items():
            grafia = GRAFIAS_VISTAS.get(nome, "")
            outra = min(c["no_lugar"].get(grafia, 0), c["ditas"] - c["certas"])
            linhas.append({"temporada": video["temporada"], "episodio": video["episodio"],
                           "video_id": video["id"], "nome": nome, "ditas": c["ditas"],
                           "certas": c["certas"], "outra_grafia": grafia if outra else "",
                           "com_outra_grafia": outra})
    return linhas
