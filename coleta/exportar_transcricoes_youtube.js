// Gera um arquivo com as legendas guardadas no navegador por
// extrair_transcricao_youtube.js.
//
// Como usar: depois de rodar a extração em cada vídeo novo, abra o console em
// qualquer página do youtube.com (no mesmo navegador), cole este código e
// aperte Enter. O arquivo cdb_transcricoes_novas_AAAA-MM-DD.json é baixado;
// mova-o para data/raw/. Passo a passo em references/coleta.md.
//
// Escrito em 14/12/2026. A exportação da coleta original não foi guardada.
(async () => {
  const db = await new Promise((res, rej) => {
    const r = indexedDB.open("cdb", 1);
    r.onupgradeneeded = () => r.result.createObjectStore("t");
    r.onsuccess = () => res(r.result);
    r.onerror = rej;
  });
  const guardados = await new Promise((res, rej) => {
    const r = db.transaction("t").objectStore("t").getAll();
    r.onsuccess = () => res(r.result);
    r.onerror = rej;
  });
  if (!guardados.length) return "Nada guardado neste navegador.";

  const hoje = new Date().toISOString().slice(0, 10);
  const saida = {
    fonte: "youtube.com",
    extraido_em: hoje,
    episodios: guardados.map((g) => ({ vid: g.vid, titulo: g.title, segmentos: g.segs })),
  };
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([JSON.stringify(saida)], { type: "application/json" }));
  link.download = `cdb_transcricoes_novas_${hoje}.json`;
  link.click();
  return `${guardados.length} vídeo(s) no arquivo.`;
})();
