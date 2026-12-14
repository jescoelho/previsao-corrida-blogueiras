// Extrai a transcrição de um vídeo do YouTube aberto no navegador.
//
// Como foi usado: com a página do vídeo aberta (youtube.com/watch?v=...),
// este código roda no console do navegador. Ele abre o painel
// "Mostrar transcrição" do próprio YouTube, rola o painel até carregar tudo,
// lê os pares [tempo, texto] e guarda no IndexedDB do navegador (banco "cdb").
// Depois de passar por todos os episódios, o conteúdo do banco foi exportado
// para data/raw/cdb_transcricoes_raw.json. Detalhes em references/coleta.md.
//
// O painel mostra a legenda que o YouTube tiver para o vídeo: feita por
// pessoas, quando existe (temporadas 3 e 4), ou gerada automaticamente.
(async () => {
  const vid = new URLSearchParams(location.search).get("v");
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  // espera a página carregar e pausa o vídeo
  for (let i = 0; i < 30 && !document.querySelector("ytd-watch-metadata h1"); i++) await sleep(500);
  await sleep(1500);
  const video = document.querySelector("video");
  if (video) { video.muted = true; video.pause(); }

  // abre o painel de transcrição
  const acharPainel = () =>
    [...document.querySelectorAll('ytd-engagement-panel-section-list-renderer[visibility*="EXPANDED"]')]
      .find((p) => /Pesquisar transcri|Search transcript/i.test(p.innerText) && p.innerText.length > 500);
  let painel;
  for (let t = 0; t < 8; t++) {
    painel = acharPainel();
    if (painel) break;
    const expandir = document.querySelector("#description-inline-expander #expand");
    if (expandir) expandir.click();
    [...document.querySelectorAll("button")]
      .filter((b) => /Mostrar transcri|Show transcript/i.test((b.textContent || "") + (b.getAttribute("aria-label") || "")))
      .forEach((b) => b.click());
    await sleep(2500);
  }
  if (!painel) return vid + " NO_TRANSCRIPT";

  // rola até o fim, até o texto parar de crescer
  let anterior = -1;
  for (let i = 0; i < 15; i++) {
    const tamanho = painel.innerText.length;
    if (tamanho === anterior) break;
    anterior = tamanho;
    painel.querySelectorAll("*").forEach((e) => { if (e.scrollHeight > e.clientHeight + 50) e.scrollTop = e.scrollHeight; });
    await sleep(1500);
  }

  // lê os pares [tempo, texto]; pula a linha de duração por extenso
  // que o YouTube coloca para leitores de tela ("1 minuto, 5 segundos")
  const linhas = painel.innerText.split("\n").map((s) => s.trim()).filter(Boolean);
  const tempo = /^(\d{1,2}:)?\d{1,2}:\d{2}$/;
  const duracao = /^\d+ (horas?|minutos?|segundos?)(,? (e )?\d+ (minutos?|segundos?))*$/;
  const segmentos = [];
  for (let i = 0; i < linhas.length; i++) {
    if (tempo.test(linhas[i])) {
      let j = i + 1;
      if (j < linhas.length && duracao.test(linhas[j])) j++;
      if (j < linhas.length && !tempo.test(linhas[j])) { segmentos.push([linhas[i], linhas[j]]); i = j; }
    }
  }

  // guarda no IndexedDB do navegador
  const titulo = document.title.replace(/^\(\d+\) /, "").replace(/ - YouTube$/, "");
  const db = await new Promise((res, rej) => {
    const r = indexedDB.open("cdb", 1);
    r.onupgradeneeded = () => r.result.createObjectStore("t");
    r.onsuccess = () => res(r.result);
    r.onerror = rej;
  });
  await new Promise((res, rej) => {
    const tx = db.transaction("t", "readwrite");
    tx.objectStore("t").put({ vid, title: titulo, segs: segmentos, at: Date.now() }, vid);
    tx.oncomplete = res;
    tx.onerror = rej;
  });
  return `${vid} ok ${segmentos.length} segmentos, último em ${(segmentos.at(-1) || [""])[0]}`;
})();
