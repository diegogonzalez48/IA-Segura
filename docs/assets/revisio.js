// Marca en vermell les pàgines que han passat el termini de revisió. Es calcula al navegador: no envia res enlloc.
(function () {
  function revisa() {
    document.querySelectorAll(".revisio[data-revisio]").forEach(function (p) {
      if (p.classList.contains("caducada")) return;
      var dies = Math.floor((Date.now() - Date.parse(p.dataset.revisio)) / 86400000);
      if (!(dies > Number(p.dataset.dies))) return;
      p.classList.add("caducada");
      var avis = document.createElement("strong");
      avis.textContent = "⚠ Atenció: fa " + dies + " dies que ningú no revisa aquesta pàgina. Pot ser incorrecta. ";
      p.prepend(avis);
    });
  }
  if (typeof document$ !== "undefined") document$.subscribe(revisa);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", revisa);
  else revisa();
})();
