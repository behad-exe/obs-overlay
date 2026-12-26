================================================================================
BROADCAST GRAPHICS SYSTEM — OVERLAY PACKAGE (g_ppy1)
================================================================================

Este proyecto contiene un conjunto de 5 overlays profesionales para OBS basados en
HTML, CSS y JavaScript nativos. Diseñados bajo una estética oscura futurista con
acentos violeta (#B79CFF).

--- ESTRUCTURA DE ARCHIVOS ---
/escenas/                -> Colección de OBS (importar en OBS: Colección > Importar)
/assets/icons/           -> Iconos SVG reales de marcas (Twitch, Kick, TikTok, etc.)
/scripts/main.js         -> Lógica de relojes y temporizadores
/styles/main.css         -> Sistema de diseño, variables y animaciones
scene-*.html             -> Archivos individuales para Browser Sources
server.py                -> Servidor local para servir archivos (necesario para iFrames)
index.html               -> Página de previsualización y galería

--- CONFIGURACIÓN EN OBS (Browser Source: 1920×1080) ---
Los overlays usan canal alfa: la página y las zonas transparentes no dibujan
fondo, solo se ve lo que el overlay dibuja (barras, paneles y textos).
Los overlays son responsive: el lienzo 1920×1080 se escala a la ventana sin
deformar nada. El juego mantiene 16:9.
Solo son transparentes las ventanas de captura:
- Jugando: avatar y juego.
- Iniciar, Esperar, Pausa y Fin: avatar.
El chat tiene fondo opaco (no es transparente).
Cada ventana tiene un marco dibujado (borde de 2 px, esquinas y etiqueta con su
nombre). El interior de las ventanas transparentes es totalmente transparente.

ORDEN DE CAPAS EN OBS (de abajo hacia arriba en la lista de fuentes):
1. Abajo del todo: tus fuentes de video (Juego, Avatar VTuber, Chat).
2. Arriba de ellas: el Browser Source del overlay (scene-*.html).

Así las fuentes se ven a través de las zonas transparentes del overlay.
La colección importada (escenas/g_ppy1-escenas.json) ya trae este orden:
"Overlay - Jugando" está arriba de "Window Capture".

COORDENADAS DE VENTANAS (Escena "Jugando", según el CSS de scene-jugando.html):
- Avatar VTuber   : X 24  · Y 88  · 296×296
- Chat (All-Chat) : X 24  · Y 408 · 296×536
- Juego (16:9)    : X 359 · Y 88  · 1522×856

--- SERVIDOR Y PUBLICACIÓN (TAILSCALE) ---
Se requiere un servidor local para que los iFrames funcionen correctamente:
1. Local: `python server.py` -> http://localhost:8000
2. HTTPS (Tu Tailnet): `python server.py --serve`
   -> URL: https://<tu-maquina>.<tu-tailnet>.ts.net/scene-jugando.html
   (Ideal si OBS corre en otro PC de tu red).
3. Público: `python server.py --funnel`
Antes de --serve o --funnel ejecuta una vez `tailscale up` (login en navegador).

--- EDICIÓN ---
- Handles sociales: Edita directamente en cada `scene-*.html` (busca las etiquetas <span> con los nombres).
- Chat: Configurado mediante iFrame desde https://allch.at/
  (URL del overlay: https://allch.at/overlay/622fd9d7-0376-4982-b6b0-bcf0eb28933d).
- Avatar: Usa el marco transparente X 24 · Y 88 para alinear tu modelo VTuber.

--- RECURSOS ---
- All-Chat (Chat Overlay): https://allch.at
- Tailscale (Serve/Funnel): https://tailscale.com
================================================================================
