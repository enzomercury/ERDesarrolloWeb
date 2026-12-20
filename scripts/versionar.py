"""Agrega ?v=<hash> a /assets/styles.css y /assets/main.js en todas las páginas.

Así, cada vez que cambian esos archivos, el navegador descarga la versión
nueva en lugar de usar la que tenía guardada en caché.

Uso (desde la raíz del repositorio, después de generar-pt.py y paginas.py):
    python3 scripts/versionar.py
"""
import hashlib
import pathlib
import re

raiz = pathlib.Path(__file__).resolve().parent.parent
assets = ['styles.css', 'main.js']
version = {a: hashlib.sha1((raiz / 'assets' / a).read_bytes()).hexdigest()[:8] for a in assets}

cambiados = 0
for html in raiz.rglob('*.html'):
    if '.git' in html.parts:
        continue
    texto = html.read_text(encoding='utf-8')
    nuevo = texto
    for a, v in version.items():
        nuevo = re.sub(r'/assets/' + re.escape(a) + r'(\?v=[0-9a-f]+)?"', f'/assets/{a}?v={v}"', nuevo)
    if nuevo != texto:
        html.write_text(nuevo, encoding='utf-8')
        cambiados += 1
print('versiones:', version, '· páginas actualizadas:', cambiados)
