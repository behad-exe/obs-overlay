/* Violet Noir — fondo sincronizado y escala responsive */
(function () {
  "use strict";

  // Mismo fondo en todas las escenas: la animación usa la hora actual como fase.
  document.documentElement.style.setProperty("--sync", (Date.now() / 1000).toFixed(2) + "s");

  // Escala el lienzo 1920×1080 a la ventana sin deformar. El juego 16:9 conserva su proporción.
  function fitStage() {
    const stage = document.querySelector(".stage");
    if (!stage) return;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const s = Math.min(vw / 1920, vh / 1080);
    const ox = (vw - 1920 * s) / 2;
    const oy = (vh - 1080 * s) / 2;
    stage.style.transform = "translate(" + ox + "px," + oy + "px) scale(" + s + ")";
  }
  fitStage();
  window.addEventListener("resize", fitStage);
})();
