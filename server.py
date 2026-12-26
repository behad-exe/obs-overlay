#!/usr/bin/env python3
"""Servidor local de overlays OBS con publicación vía Tailscale.

Uso básico (local + tailnet por IP):
    python server.py
    -> Sirve en http://localhost:8000 y, si Tailscale está conectado en esta
       máquina, también en http://<IP-Tailscale>:8000 desde cualquier
       dispositivo de tu tailnet (ideal para OBS en otro PC).

HTTPS bonito con Tailscale Serve (solo tu tailnet):
    python server.py --serve
    -> Ejecuta `tailscale serve --bg 8000` y sirve en
       https://<tu-maquina>.<tu-tailnet>.ts.net/scene-*.html

Público en internet con Tailscale Funnel:
    python server.py --funnel
    -> Ejecuta `tailscale funnel --bg 8000` (cualquiera con la URL entra).

Primera vez: `tailscale up` una sola vez en esta máquina (login en navegador).
Apagar la publicación: `tailscale serve reset` / `tailscale funnel reset`.
"""
import argparse
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
import webbrowser

PORT = 8000
ROOT = os.path.dirname(os.path.abspath(__file__))
SCENES = ["scene-iniciar.html", "scene-jugando.html", "scene-esperar.html",
          "scene-pausa.html", "scene-fin.html"]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass


def tailscale_info():
    """Devuelve (exe, dns_name, [ips]) o (exe, '', []) si no hay sesión."""
    exe = shutil.which("tailscale")
    if not exe:
        return None, "", []
    try:
        out = subprocess.run([exe, "status", "--json"], capture_output=True,
                             text=True, timeout=8)
        data = json.loads(out.stdout or "{}")
    except Exception:
        return exe, "", []
    me = data.get("Self") or {}
    dns = (me.get("DNSName") or "").rstrip(".")
    ips = me.get("TailscaleIPs") or []
    return exe, dns, ips


def publish(exe, mode, port):
    """Activa Serve o Funnel en segundo plano. Devuelve True si tuvo éxito."""
    if not exe:
        print("Tailscale no encontrado en el PATH. Instálalo desde https://tailscale.com/download")
        return False
    print("Activando `tailscale %s --bg %d` ..." % (mode, port))
    try:
        r = subprocess.run([exe, mode, "--bg", str(port)], capture_output=True,
                           text=True, timeout=90)
    except Exception as e:
        print("No se pudo ejecutar Tailscale:", e)
        return False
    if r.stdout.strip():
        print(r.stdout.strip())
    if r.returncode != 0:
        print(r.stderr.strip() or "Tailscale devolvió error (¿sesión sin iniciar?).")
        print("Haz una vez:  tailscale up   y luego vuelve a ejecutar este comando.")
        return False
    return True


def print_urls(label, bases):
    print("\n%s" % label)
    for base in bases:
        for s in SCENES:
            print("  %s/%s" % (base, s))


def main():
    ap = argparse.ArgumentParser(description="Servidor de overlays OBS (local + Tailscale)")
    ap.add_argument("-p", "--port", type=int, default=PORT, help="Puerto (default 8000)")
    ap.add_argument("--host", default="0.0.0.0", help="Interfaz (default 0.0.0.0 = todas)")
    ap.add_argument("-n", "--no-browser", action="store_true", help="No abrir el navegador")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--serve", action="store_true",
                      help="Publicar en HTTPS solo para tu tailnet (tailscale serve)")
    mode.add_argument("--funnel", action="store_true",
                      help="Publicar en internet para cualquiera con la URL (tailscale funnel)")
    args = ap.parse_args()

    os.chdir(ROOT)
    exe, dns, ips = tailscale_info()

    try:
        httpd = socketserver.ThreadingTCPServer((args.host, args.port), QuietHandler)
        httpd.allow_reuse_address = True
    except OSError:
        print("Puerto %d en uso. Prueba: python server.py -p 8080" % args.port)
        sys.exit(1)

    print("=" * 58)
    print("OVERLAY SERVER — OBS Browser Source")
    print("=" * 58)
    print_urls("Local:", ["http://localhost:%d" % args.port])

    bases_https = []
    if ips:
        print_urls("Tu tailnet (IP de Tailscale):",
                   ["http://%s:%d" % (ips[0], args.port)])
    if dns:
        bases_https = ["https://%s" % dns]
        print_urls("Tu tailnet (MagicDNS):", bases_https)

    published = False
    if args.serve or args.funnel:
        published = publish(exe, "funnel" if args.funnel else "serve", args.port)
        if published and dns:
            tag = "PÚBLICO (Funnel)" if args.funnel else "Solo tu tailnet (Serve)"
            print_urls("Publicado — %s:" % tag, ["https://%s" % dns])
            print("Para quitarlo: tailscale %s reset" % ("funnel" if args.funnel else "serve"))
    elif not ips and not dns:
        print("\nTailscale: sin sesión en esta máquina (o no instalado).")
        print(" 1) Una vez:  tailscale up")
        print(" 2) HTTPS solo-tailnet:  python server.py --serve")
        print("    URL pública en internet: python server.py --funnel")
    elif dns and not (args.serve or args.funnel):
        print("\nConsejo para OBS en otro PC: python server.py --serve")
        print("y usa las URLs https://%s/scene-*.html de arriba." % dns)

    print("\nCtrl+C para detener el servidor local.\n")

    if not args.no_browser:
        webbrowser.open("http://localhost:%d/" % args.port)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor local detenido.")
        if published:
            print("(La publicación de Tailscale sigue activa; quítala con el comando reset de arriba.)")


if __name__ == "__main__":
    main()
