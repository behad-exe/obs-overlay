/* Violet Noir — relojes, cuenta atrás y escala responsive */
(function () {
  "use strict";
  const pad = (n) => String(n).padStart(2, "0");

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

  function tickClocks() {
    const now = new Date();
    const time = pad(now.getHours()) + ":" + pad(now.getMinutes()) + ":" + pad(now.getSeconds());
    document.querySelectorAll("[data-clock]").forEach((el) => { el.textContent = time; });
    const date = pad(now.getDate()) + " / " + pad(now.getMonth() + 1) + " / " + now.getFullYear();
    document.querySelectorAll("[data-date]").forEach((el) => { el.textContent = date; });
  }
  tickClocks();
  setInterval(tickClocks, 1000);

  const cdHost = document.querySelector("[data-countdown]");
  if (cdHost) {
    const total = Math.max(1, parseInt(cdHost.getAttribute("data-countdown"), 10) || 300);
    const end = Date.now() + total * 1000;
    const txt = document.getElementById("cdTime");
    function tickCd() {
      const remain = Math.max(0, Math.ceil((end - Date.now()) / 1000));
      if (txt) txt.textContent = pad(Math.floor(remain / 60)) + ":" + pad(remain % 60);
      if (remain > 0) setTimeout(tickCd, 250);
    }
    tickCd();
  }
})();
