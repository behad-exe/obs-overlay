================================================================================
BROADCAST GRAPHICS SYSTEM — OVERLAY PACKAGE (g_ppy1)
================================================================================

Este proyecto contiene un conjunto de 5 overlays profesionales para OBS basados en
HTML, CSS y JavaScript nativos. El diseño principal es Violet Noir: fondo negro
con morado, tipografía blanca, fondo animado en bucle y acento violeta (#8B5CF6).

--- ESTRUCTURA DE ARCHIVOS ---
/escenas/                -> Colección de OBS (importar en OBS: Colección > Importar)
/assets/icons/           -> Iconos SVG reales de marcas (Twitch, Kick, TikTok, etc.)
/disenos/violet-noir/    -> Diseño principal: styles.css y main.js que usan scene-*.html
/disenos/                -> Otros diseños: sidebar-split, sticker-pop, terminal-crt
scene-*.html             -> Archivos individuales para Browser Sources (Violet Noir)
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
La colección importada (escenas/g_ppy1-escenas.json, nombre "g_ppy1-violet-noir")
usa las 5 escenas de Violet Noir en GitHub Pages y ya trae este orden:
"Overlay - Jugando" está arriba de "Window Capture".
Posiciones: las 5 capas de overlay van en X 0, Y 0, escala 100 % (1920×1080).
Window Capture va en X 472, Y 96, escala 73.33 %, y equivale a 1408×792.

COORDENADAS DE VENTANAS (Escena "Jugando", según el CSS de Violet Noir):
- Avatar VTuber   : X 48  · Y 230 · 260×260
- Chat (All-Chat) : X 48  · Y 520 · 260×420
- Juego (16:9)    : X 472 · Y 96  · 1408×792

--- PUBLICACIÓN (GITHUB PAGES) ---
El overlay se publica con GitHub Pages desde la rama `main`:
- Galería:   https://behad-exe.github.io/obs-overlay/
- Escena:    https://behad-exe.github.io/obs-overlay/scene-jugando.html
- Otros diseños: https://behad-exe.github.io/obs-overlay/disenos/sidebar-split/scene-jugando.html
Añade la URL de la escena como Browser Source en OBS (1920×1080).
Para publicar un cambio: haz commit y push a `main`. Pages se actualiza solo.

--- EDICIÓN ---
- Handles sociales: Edita directamente en cada `scene-*.html` (busca las etiquetas <span> con los nombres).
- Chat: Configurado mediante iFrame desde https://allch.at/
  (URL del overlay: https://allch.at/overlay/622fd9d7-0376-4982-b6b0-bcf0eb28933d).
- Avatar: Usa el marco transparente X 48 · Y 230 · 260×260 para alinear tu modelo VTuber.

--- RECURSOS ---
- All-Chat (Chat Overlay): https://allch.at
================================================================================
