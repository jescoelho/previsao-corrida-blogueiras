// Conta, no mesmo vídeo, como os nomes aparecem na legenda feita por pessoas e
// na automática. Baixa só contagens: nenhuma legenda é salva.
//
// Como usar: abra um dos vídeos da lista no youtube.com, cole este código no
// console e espere cerca de 2 minutos. O arquivo nomes_legenda_youtube.json é
// baixado; mova-o para data/raw/. Só funciona em vídeos com as duas legendas.
//
// Os vídeos são dois da temporada 3 e dois da 4; os nomes são o primeiro nome
// de quem ainda competia no episódio.
(async () => {
  const T3 = ["lidyanne", "nathalia", "paloma", "weel", "luna", "gabriel", "jessica", "jade", "lye", "duds"];
  const T4 = ["elay", "jahde", "erick", "dacota", "rafa", "paula", "cris", "isabela", "hillary", "elu"];
  const sem = (nomes, ...fora) => nomes.filter((n) => !fora.includes(n));
  const VIDEOS = [
    { id: "T5eMphFC84E", temporada: 3, episodio: 2, nomes: sem(T3, "duds") },
    { id: "3RbL9cR4Tks", temporada: 3, episodio: 4, nomes: sem(T3, "duds", "lye", "jade") },
    { id: "mgmVkVKje44", temporada: 4, episodio: 1, nomes: T4 },
    { id: "9cFpfhk5RPY", temporada: 4, episodio: 2, nomes: sem(T4, "elu") },
  ];
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const normalizar = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  // tira as marcas de quem fala ("[Edu]"), que a automática não tem
  const palavras = (s) => normalizar(s.replace(/\[[^\]]*\]/g, " ")).match(/[a-z0-9]+/g) || [];

  performance.setResourceTimingBufferSize(5000);
  const player = document.querySelector("#movie_player");
  const video = document.querySelector("video");

  async function baixar(id, automatica) {
    for (let tentativa = 0; tentativa < 3; tentativa++) {
      player.loadModule("captions");
      await sleep(1000);
      const faixas = player.getOption("captions", "tracklist", { includeAsr: true }) || [];
      const faixa = faixas.find((f) => f.languageCode.startsWith("pt") && (f.kind === "asr") === automatica);
      if (faixa) player.setOption("captions", "track", faixa);
      await sleep(3000);
      const url = performance.getEntriesByType("resource").map((e) => e.name)
        .filter((n) => n.includes("/api/timedtext") && n.includes("v=" + id) && n.includes("kind=asr") === automatica)
        .at(-1);
      if (url) {
        const texto = await (await fetch(url)).text();
        if (texto.startsWith("{")) return JSON.parse(texto).events.filter((e) => e.segs);
      }
    }
    return null;
  }

  function contar(nomes, pessoas, auto) {
    const palavrasAuto = auto.flatMap((e) =>
      e.segs.flatMap((s) => palavras(s.utf8).map((p) => ({ p, t: e.tStartMs + (s.tOffsetMs || 0), usada: false }))));
    const porNome = Object.fromEntries(nomes.map((n) => [n, { ditas: 0, certas: 0, no_lugar: {} }]));
    for (const e of pessoas) {
      for (const p of palavras(e.segs.map((s) => s.utf8).join(""))) {
        if (!porNome[p]) continue;
        porNome[p].ditas++;
        const perto = palavrasAuto.filter((w) => w.t >= e.tStartMs - 5000 && w.t <= e.tStartMs + (e.dDurationMs || 0) + 5000);
        const achada = perto.find((w) => w.p === p && !w.usada);
        if (achada) { achada.usada = true; porNome[p].certas++; continue; }
        // palavras parecidas que a automática escreveu ali (mesma letra inicial)
        for (const w of perto) {
          if (w.p[0] === p[0] && Math.abs(w.p.length - p.length) <= 2 && !nomes.includes(w.p))
            porNome[p].no_lugar[w.p] = (porNome[p].no_lugar[w.p] || 0) + 1;
        }
      }
    }
    return porNome;
  }

  const videos = [];
  const falhas = [];
  window.andamento = [];
  video.muted = true;
  for (const { id, temporada, episodio, nomes } of VIDEOS) {
    let pessoas = null, auto = null;
    for (let vez = 0; vez < 2 && !(pessoas && auto); vez++) {
      performance.clearResourceTimings();
      player.loadVideoById(id);
      await sleep(4000);
      video.play().catch(() => {});
      auto = await baixar(id, true);
      pessoas = await baixar(id, false);
      video.pause();
    }
    if (pessoas && auto) videos.push({ id, temporada, episodio, nomes: contar(nomes, pessoas, auto) });
    else falhas.push(id);
    window.andamento.push(id + (pessoas && auto ? " ok" : " erro"));
  }
  if (falhas.length) { window.andamento.push("incompleto: nada foi baixado"); return; }

  const saida = { fonte: "youtube.com", extraido_em: new Date().toISOString().slice(0, 10), videos };
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([JSON.stringify(saida)], { type: "application/json" }));
  link.download = "nomes_legenda_youtube.json";
  link.click();
  window.andamento.push("baixado");
})();
