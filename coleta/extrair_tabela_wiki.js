/*
 * Lê a tabela de progresso de cada temporada na Wiki Corrida das Blogueiras.
 *
 * Como usar: abra qualquer página de corridadasblogueiras.fandom.com, abra o
 * console do navegador (F12), cole este arquivo e aperte Enter. Quando aparecer
 * "Pronto", digite copy(tabelasWiki). O resultado sai no formato de
 * data/raw/cdb_progresso_wiki.json. Não sobrescreva o arquivo da coleta
 * original: salve com outro nome e compare.
 *
 * Escrito em 14/12/2026, depois da coleta original (07/12/2026), cujo código
 * não foi guardado. Veja references/coleta.md.
 */
async function extrairTabelas() {
  const temporadas = {};
  for (let t = 1; t <= 8; t++) {
    const url = `/pt-br/wiki/Corrida_das_Blogueiras_(${t}%C2%AA_Temporada)`;
    const resposta = await fetch(url);
    if (!resposta.ok) throw new Error(`T${t}: ${resposta.status}`);
    const doc = new DOMParser().parseFromString(await resposta.text(), "text/html");
    const tabela = [...doc.querySelectorAll("table")].find(
      (tab) => tab.rows[0]?.cells[0]?.textContent.trim() === "Rank" &&
               tab.rows[0].textContent.includes("Ep."));
    if (!tabela) throw new Error(`T${t}: tabela não encontrada`);
    temporadas[t] = [...tabela.rows].map(
      (linha) => [...linha.cells].map((celula) => celula.textContent.trim()));
  }
  return temporadas;
}

extrairTabelas().then((temporadas) => {
  const saida = {
    fonte: "corridadasblogueiras.fandom.com/pt-br",
    extraido_em: new Date().toISOString().slice(0, 10),
    temporadas,
  };
  window.tabelasWiki = JSON.stringify(saida);
  console.log("Pronto. Digite copy(tabelasWiki) para copiar.");
});
