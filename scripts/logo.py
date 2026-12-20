# Genera el logo de ER|devs (propuesta B: etiqueta de código) como SVG vectorial.
# Uso: python3 scripts/logo.py <JetBrainsMono-ExtraBold.ttf> <SpaceGrotesk-Bold.ttf>
import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONO, SANS = TTFont(sys.argv[1]), TTFont(sys.argv[2])
ORANGE, BONE, GRAPH, DARK = '#FF6B2C', '#F3EDE5', '#22242A', '#16171B'

def runs(font, parts, size, x0, baseline, track=0.0):
    """parts: [(texto, color)] -> (lista de (path, color), ancho)"""
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm
    k = size / upm; x = x0; out = []
    for text, color in parts:
        d = []
        for ch in text:
            g = cmap[ord(ch)]
            pen = SVGPathPen(gs)
            gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, baseline)))
            d.append(pen.getCommands())
            x += (gs[g].width + track * upm) * k
        out.append((' '.join(d), color))
    return out, x - x0

def bounds(font, text, size, track=0.0):
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm
    k = size / upm; x = 0; ymin, ymax = 1e9, -1e9
    for ch in text:
        g = cmap[ord(ch)]; bp = BoundsPen(gs); gs[g].draw(bp)
        if bp.bounds:
            ymin = min(ymin, bp.bounds[1] * k); ymax = max(ymax, bp.bounds[3] * k)
        x += (gs[g].width + track * upm) * k
    return x, ymin, ymax

def mark(fill=GRAPH, stroke=ORANGE, bone=BONE, size=64):
    # Ícono: "<ER/>" dentro de un cuadrado redondeado
    fs, tr = 19, -0.06
    w, ymin, ymax = bounds(MONO, '<ER/>', fs, tr)
    x0 = (64 - w) / 2 + 0.6
    base = 32 + (ymax + ymin) / 2
    paths, _ = runs(MONO, [('<', stroke), ('ER', bone), ('/>', stroke)], fs, x0, base, tr)
    p = ''.join(f'<path fill="{c}" d="{d}"/>' for d, c in paths)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}">'
            f'<rect x="2" y="2" width="60" height="60" rx="15" fill="{fill}" stroke="{stroke}" stroke-width="3"/>{p}</svg>')

def horizontal(text_color, fill=GRAPH, bone=BONE):
    # Logo horizontal: ícono + "<ER/> devs"
    fs = 44
    _, ymin, ymax = bounds(SANS, '<ER/> devs', fs)
    h = 64; base = h / 2 + (ymax + ymin) / 2
    paths, w = runs(SANS, [('<', ORANGE), ('ER', text_color), ('/>', ORANGE), (' devs', text_color)], fs, 82, base, -0.02)
    icon = mark(fill=fill, bone=bone).replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">', '<g>').replace('</svg>', '</g>')
    p = ''.join(f'<path fill="{c}" d="{d}"/>' for d, c in paths)
    W = round(82 + w + 2)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}">{icon}{p}</svg>'

def save(path, svg):
    open(os.path.join(ROOT, path), 'w').write(svg + '\n'); print('ok', path)

save('favicon.svg', mark())
save('brand/logo-icono.svg', mark())
save('brand/logo-horizontal-fondo-oscuro.svg', horizontal(BONE))
save('brand/logo-horizontal-fondo-claro.svg', horizontal(DARK, fill=DARK))
