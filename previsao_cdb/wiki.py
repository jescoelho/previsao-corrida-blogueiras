"""
Leitura das células da tabela de progresso da wiki.

Cada célula traz o resultado da participante no episódio, às vezes com texto
extra ("SALVOLider doTime", "SALVA(Desafio 3)"). Aqui ele é reduzido a uma
categoria.
"""
import unicodedata

# Participante estava competindo no episódio.
EM_JOGO = {"VENCEU", "BOM", "SALVA", "RUIM", "FLOP", "ELIM", "DESIST", "FINALISTA"}

# Valor da última coluna para quem chegou à final.
POSICOES_FINAIS = {"VENCEDORA", "VENCEDOR", "VICECAMPEA", "VICECAMPEAO",
                   "TERCEIROLUGAR", "QUARTOLUGAR"}


def sem_acento_maiusculo(valor: str) -> str:
    v = unicodedata.normalize("NFKD", valor).encode("ascii", "ignore").decode()
    return v.upper().replace(" ", "")


def resultado_base(valor: str) -> str:
    """Reduz a célula a uma categoria: VENCEU, BOM, SALVA, RUIM, FLOP, ELIM,
    DESIST, FINALISTA ou FORA_DO_JOGO."""
    v = sem_acento_maiusculo(valor)
    if "DESIST" in v:
        return "DESIST"
    for prefixo, categoria in [("ELIM", "ELIM"), ("FLOP", "FLOP"), ("VENCEU", "VENCEU"),
                               ("BOM", "BOM"), ("SALV", "SALVA"), ("RUIM", "RUIM"),
                               ("FINALISTA", "FINALISTA")]:
        if v.startswith(prefixo):
            return categoria
    return "FORA_DO_JOGO"  # vazio, convidada, final, repescagem, TBA etc.


def jogou_depois_de_sair(progresso, eliminacoes) -> list:
    """(temporada, participante, saiu no episódio, episódios depois) de quem aparece
    competindo depois de eliminada sem ter voltado na repescagem."""
    achados = []
    sairam = eliminacoes[eliminacoes.ep_saida.notna() & (eliminacoes.voltou_na_repescagem == 0)]
    for r in sairam.itertuples():
        depois = progresso[(progresso.temporada == r.temporada) & (progresso.participante == r.participante)
                           & (progresso.episodio > r.ep_saida) & progresso.resultado.isin(EM_JOGO)]
        if len(depois):
            achados.append((r.temporada, r.participante, int(r.ep_saida), sorted(depois.episodio.tolist())))
    return achados


def flop_sem_saida(progresso) -> list:
    """(temporada, episódio) com Flop e sem ninguém eliminada nem desistente."""
    grupos = progresso.groupby(["temporada", "episodio"]).resultado.agg(set)
    return [chave for chave, r in grupos.items() if "FLOP" in r and not r & {"ELIM", "DESIST"}]
