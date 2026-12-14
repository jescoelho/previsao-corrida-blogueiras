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
