/* Overlay Package — JS nativo (sin controles ni navegación dentro de los overlays)
   Relojes, temporizadores, cuenta atrás y escala responsive del lienzo. */
(function () {
  "use strict";
  const pad = (n) => String(n).padStart(2, "0");

  // Escala el lienzo 1920×1080 al tamaño de la ventana sin deformar nada.
  // En OBS (1920×1080) la escala es 1. El juego 16:9 conserva su proporción.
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

  function tickClocks() {
    const now = new Date();
    const time = pad(now.getHours()) + ":" + pad(now.getMinutes()) + ":" + pad(now.getSeconds());
    document.querySelectorAll("[data-clock]").forEach((el) => { el.textContent = time; });
    const date = pad(now.getDate()) + " / " + pad(now.getMonth() + 1) + " / " + now.getFullYear();
    document.querySelectorAll("[data-date]").forEach((el) => { el.textContent = date; });
  }
  tickClocks();
  setInterval(tickClocks, 1000);

  // Cronómetro de sesión (HUD JUGANDO): cuenta desde que OBS carga la fuente.
  const started = Date.now();
  function tickElapsed() {
    const s = Math.floor((Date.now() - started) / 1000);
    const txt = pad(Math.floor(s / 3600)) + ":" + pad(Math.floor((s % 3600) / 60)) + ":" + pad(s % 60);
    document.querySelectorAll("[data-elapsed]").forEach((el) => { el.textContent = txt; });
  }
  if (document.querySelector("[data-elapsed]")) { tickElapsed(); setInterval(tickElapsed, 1000); }

  // Cuenta atrás (ESPERA): data-duration = segundos. Actualiza texto, arco y barra.
  const cdHost = document.querySelector("[data-countdown]");
  if (cdHost) {
    const total = Math.max(1, parseInt(cdHost.getAttribute("data-countdown"), 10) || 300);
    const end = Date.now() + total * 1000;
    const txt = document.getElementById("cdTime");
    const arc = document.getElementById("cdArc");
    const bar = document.getElementById("cdBarFill");
    const circ = 2 * Math.PI * 268; // r=268 del arco principal
    function tickCd() {
      let remain = Math.max(0, Math.ceil((end - Date.now()) / 1000));
      if (txt) txt.textContent = pad(Math.floor(remain / 60)) + ":" + pad(remain % 60);
      const p = remain / total;
      if (arc) arc.style.strokeDashoffset = String(circ * (1 - p));
      if (bar) bar.style.transform = "scaleX(" + p + ")";
      if (remain > 0) setTimeout(tickCd, 250);
    }
    tickCd();
  }
})();
