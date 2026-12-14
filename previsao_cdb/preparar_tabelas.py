"""
Gera, a partir dos dados brutos, as tabelas de apoio do projeto:

  indice_episodios.csv     um episódio por linha: temporada, ordem, vídeo, tamanho da legenda
  progresso_wiki_longo.csv um resultado por participante e episódio, como está na wiki
  eliminacoes.csv          gabarito: quando e como cada participante saiu

A conferência do gabarito com as transcrições (tarefa 2.2) está no notebook
02_entendimento_dos_dados.ipynb; o resultado dela entra aqui como observação.

Uso (na raiz do projeto): python -m previsao_cdb.preparar_tabelas
"""
import re

import pandas as pd

from previsao_cdb import dados
from previsao_cdb.nomes import limpar_nome
from previsao_cdb.wiki import POSICOES_FINAIS, resultado_base, sem_acento_maiusculo

# Resultado da conferência do gabarito (tarefa 2.2, ver notebook 02).
# Nos quatro casos em que o rascunho inicial discordava da wiki, a
# transcrição confirmou a wiki.
OBSERVACOES = {
    (1, "Mariana Soeiro"): "Transcrição confirma a wiki: cai no Flop do ep. 3 (contra Renata); "
                           "a saída só é anunciada no início do ep. 4.",
    (1, "Mhanuela com H"): "Nome atual da participante. Nas legendas antigas aparece com outro "
                           "nome (tratado no dicionário de nomes, tarefa 3.1).",
    (3, "Paloma Barbiezinha"): "Transcrição confirma a wiki: sai na semifinal (ep. 8); só "
                               "Lidyanne e Nathália são anunciadas finalistas.",
    (8, "Aysha Pink"): "Transcrição confirma a wiki: não foi eliminada; a dupla Aysha e Matthel "
                       "foi a melhor do Flop do ep. 5.",
    (8, "Jheny Albano"): "Transcrição confirma a wiki: sai no ep. 6 junto com Matthel; o ep. 5 "
                         "não teve eliminação.",
    (8, "Matthel"): "Transcrição confirma a wiki: sai no ep. 6 junto com Jheny; o ep. 5 não "
                    "teve eliminação.",
}


def ordem_do_episodio(titulo: str):
    """Número do episódio no título ("Ep. 3", "EP10.") ou None para
    semifinais e finais sem número."""
    m = re.match(r"\s*EP\.?\s*(\d+)", titulo, re.IGNORECASE)
    return int(m.group(1)) if m else None


def montar_indice(transcricoes: dict) -> pd.DataFrame:
    """Ordena os vídeos de cada temporada. Episódios numerados ficam no seu
    número; os sem número vêm depois, semifinais (pela "parte") antes da final."""
    linhas = []
    for vid, ep in transcricoes.items():
        titulo = ep["titulo"]
        temporada = int(re.search(r"Blogueiras\s+(\d+)", titulo, re.IGNORECASE).group(1))
        numero = ordem_do_episodio(titulo)
        parte = re.search(r"parte\s+(\d+)", titulo, re.IGNORECASE)
        final = re.search(r"FINAL AO VIVO", titulo, re.IGNORECASE) is not None
        segs = ep["segmentos"]
        linhas.append({
            "temporada": temporada, "video_id": vid, "titulo": titulo,
            "url": f"https://www.youtube.com/watch?v={vid}",
            "n_segmentos": len(segs), "duracao_ultimo_trecho": segs[-1][0],
            "n_palavras": len(" ".join(s[1] for s in segs).split()),
            "_chave": (numero is None, final, int(parte.group(1)) if parte else 0, numero or 0),
        })
    indice = pd.DataFrame(linhas).sort_values(["temporada", "_chave"])
    indice.insert(1, "ordem", indice.groupby("temporada").cumcount() + 1)
    return indice.drop(columns="_chave").reset_index(drop=True)


def montar_progresso(wiki: dict) -> pd.DataFrame:
    """Uma linha por participante e episódio, com a célula original da wiki e
    a categoria (ver previsao_cdb/wiki.py). A linha 1 da tabela traz o nome das provas,
    na mesma ordem dos episódios."""
    linhas = []
    for temporada, tabela in wiki.items():
        cabecalho, provas, participantes = tabela[0], tabela[1], tabela[2:]
        n_eps = sum(h.startswith("Ep.") for h in cabecalho)
        for p in participantes:
            celulas = (p[5:] + [""] * n_eps)[:n_eps]
            for ep, celula in enumerate(celulas, start=1):
                linhas.append({
                    "temporada": int(temporada), "participante": limpar_nome(p[1]),
                    "colocacao_wiki": p[0], "episodio": ep,
                    "prova": provas[ep - 1] if ep - 1 < len(provas) else "",
                    "celula_wiki": celula, "resultado": resultado_base(celula),
                })
    return pd.DataFrame(linhas)


def montar_eliminacoes(progresso: pd.DataFrame) -> pd.DataFrame:
    """Uma linha por saída. Quem volta pela repescagem tem duas linhas: a
    primeira saída (voltou_na_repescagem = 1) e a saída final. Quem chegou à
    final ou ainda está no jogo tem uma linha sem episódio de saída."""
    linhas = []
    for (temporada, nome), g in progresso.groupby(["temporada", "participante"], sort=False):
        g = g.sort_values("episodio")
        celulas = [sem_acento_maiusculo(c) for c in g["celula_wiki"]]
        saidas = g[g["resultado"].isin(["ELIM", "DESIST"])]
        for r in saidas.itertuples():
            voltou = any(c.startswith("RTRN") for c in celulas[r.episodio:])
            linhas.append({"temporada": temporada, "participante": nome,
                           "colocacao_wiki": r.colocacao_wiki, "ep_saida": r.episodio,
                           "tipo_saida": "desistiu" if r.resultado == "DESIST" else "eliminada",
                           "voltou_na_repescagem": int(voltou)})
        if saidas.empty or linhas[-1]["voltou_na_repescagem"]:
            final = next((c for c in celulas if c in POSICOES_FINAIS), None)
            linhas.append({"temporada": temporada, "participante": nome,
                           "colocacao_wiki": g["colocacao_wiki"].iloc[0], "ep_saida": None,
                           "tipo_saida": f"final: {final.lower()}" if final else "em_jogo",
                           "voltou_na_repescagem": 0})
    elim = pd.DataFrame(linhas)
    elim["ep_saida"] = elim["ep_saida"].astype("Int64")
    elim["observacao"] = [OBSERVACOES.get((t, n), "") for t, n in
                          zip(elim["temporada"], elim["participante"])]
    return elim


if __name__ == "__main__":
    indice = montar_indice(dados.ler_transcricoes())
    progresso = montar_progresso(dados.ler_wiki())
    eliminacoes = montar_eliminacoes(progresso)
    faltando = set(OBSERVACOES) - set(zip(eliminacoes.temporada, eliminacoes.participante))
    assert not faltando, f"observações sem participante correspondente: {faltando}"
    dados.salvar_csv(indice, dados.ARQ_INDICE)
    dados.salvar_csv(progresso, dados.ARQ_PROGRESSO)
    dados.salvar_csv(eliminacoes, dados.ARQ_ELIMINACOES)
    print(f"{len(indice)} episódios | {len(progresso)} linhas de progresso | "
          f"{len(eliminacoes)} linhas no gabarito")
