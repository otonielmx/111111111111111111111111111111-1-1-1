#!/usr/bin/env python3
"""Regenera RESUMENES.html desde RESUMENES.md. Uso: python3 -I resumenes/construir.py"""
import html, re, subprocess
from pathlib import Path
D = Path(__file__).resolve().parent
b = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html', '--wrap=none', str(D / 'RESUMENES.md')],
                   capture_output=True, text=True, check=True).stdout
nav = []
def h1(m):
    t = re.sub('<[^>]+>', '', m.group(2))
    if not re.match(r'\d+\.', t):
        return '<h1 class="tit">' + m.group(2) + '</h1>'
    i = 's' + t.split('.')[0]
    nav.append((i, t))
    return '<h1 id="%s">%s</h1>' % (i, m.group(2))
b = re.sub(r'<h1([^>]*)>(.*?)</h1>', h1, b, flags=re.S)
b = re.sub(r'<h2[^>]*>', '<h2>', b)
b = b.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
menu = ''.join('<a href="#%s">%s</a>' % (i, html.escape(t)) for i, t in nav)
old = (D / 'RESUMENES.html').read_text()
css = old[old.index('<style>') + 7:old.index('</style>')]
(D / 'RESUMENES.html').write_text(
    '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Resúmenes TransCanada</title><style>' + css + '</style></head><body id="top"><nav aria-label="Menú de resúmenes">'
    + menu + '</nav><main>' + b + '</main><a class="up" href="#top">Menú</a></body></html>')
print(len(nav), 'secciones')
