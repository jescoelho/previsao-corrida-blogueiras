# Coleta dos dados brutos

> **Papel:** relatório de coleta dos dados brutos.  
> **Escopo:** cobre origem, método, problemas e como refazer a coleta; não cobre a descrição nem a qualidade dos dados (notebook 02).  
> **Tarefa do guia:** 2.1 Coletar os dados iniciais.  
> **Atualizado em:** 13/12/2026 · **Atualize quando:** mudar a coleta ou os dados brutos.


Os dois arquivos de `data/raw/` foram coletados pelo navegador em 07/12/2026, não por um script Python. Este documento descreve como, para que a coleta possa ser refeita e auditada.

## 1. Legendas dos episódios — `cdb_transcricoes_raw.json`

| | |
|---|---|
| **Fonte** | Vídeos dos episódios no YouTube, canal Diva Depressão / DiaTV |
| **Coletado em** | 2026-12-07 (campo `extraido_em` do arquivo) |
| **Conteúdo** | 68 vídeos, das temporadas 1 a 8 (até o ep. 6 da T8), cada um com título e lista de segmentos `[tempo, texto]` |
| **No GitHub?** | **Não.** É conteúdo do canal; está no `.gitignore` |

**Como foi coletado**

1. A lista de vídeos foi montada a partir da página de vídeos do canal, filtrando os títulos com "Corrida das Blogueiras".
2. Cada vídeo foi aberto no navegador, e o código de `coleta/extrair_transcricao_youtube.js` foi executado no console da página. Ele abre o painel **"Mostrar transcrição"** do próprio YouTube, rola o painel até carregar tudo, lê os pares tempo-texto e guarda no armazenamento local do navegador (IndexedDB).
3. Ao final, o conteúdo guardado foi exportado num único JSON: `{fonte, extraido_em, episodios: [{vid, titulo, segmentos}]}`.

**O que saber sobre o texto** (detalhes no notebook `02_entendimento_dos_dados.ipynb`, tarefa 2.4, qualidade das legendas)

- Nas temporadas 3 e 4 (fora as finais), a legenda foi feita por pessoas e marca quem fala (`[Edu] ...`). Nas demais, é a legenda automática do YouTube, sem indicação de quem fala.
- A legenda automática escreve os nomes pelo som ("Palloma" → "paloma"). Isso é tratado no dicionário de nomes (ver `docs/decisoes.md`, D9).
- `[ __ ]` é palavrão censurado pelo próprio YouTube.

**Para refazer:** repetir os passos 1 a 3. As legendas automáticas podem mudar com o tempo, então os números podem variar um pouco.

## 2. Tabelas de progresso da wiki — `cdb_progresso_wiki.json`

| | |
|---|---|
| **Fonte** | Wiki Corrida das Blogueiras no Fandom (pt-br), uma página por temporada, ex.: `corridadasblogueiras.fandom.com/pt-br/wiki/Corrida_das_Blogueiras_(6ª_Temporada)` |
| **Licença** | CC BY-SA (conteúdo da comunidade do Fandom); citada com crédito |
| **Coletado em** | 2026-12-07 (campo `extraido_em`) |
| **Conteúdo** | Para cada temporada, a tabela "progresso das participantes": uma linha por participante, uma coluna por episódio, com o resultado (VENCEU, BOM, SALVA, RUIM, FLOP, ELIM, etc.) |

**Como foi coletado:** cada página de temporada foi aberta no navegador, e o texto de cada célula da tabela de progresso foi lido linha a linha e salvo como lista de listas, sem nenhuma edição: `{fonte, extraido_em, temporadas: {"1": linhas, ...}}`. Em cada tabela, a linha 0 é o cabeçalho, a linha 1 traz o nome das provas e as demais são uma participante cada. O código usado nessa leitura não foi guardado; o JSON é a cópia fiel do que a wiki mostrava naquela data.

**Efeitos da leitura que o código do projeto corrige:**

- Os nomes vêm com as palavras coladas ("JuBarbosa"); `previsao_cdb/nomes.py` separa.
- Algumas células trazem texto extra ("SALVOLider doTime", "SALVA(Desafio 3)"); `previsao_cdb/wiki.py` reduz cada célula a uma categoria.

## 3. Das fontes brutas às tabelas do projeto

Todas as tabelas de `data/processed/` são geradas por código, na raiz do projeto:

```bash
python -m previsao_cdb.preparar_tabelas   # indice_episodios.csv, progresso_wiki_longo.csv, eliminacoes.csv
python -m previsao_cdb.montar_base        # base_treino.csv
```
