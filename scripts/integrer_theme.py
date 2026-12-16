#!/usr/bin/env python3
"""Intègre le thème approuvé au fichier HTML sans modifier son JavaScript."""
from pathlib import Path
import re

html_path = Path('index.html')
css_path = Path('theme-ivoire.css')
html = html_path.read_text(encoding='utf-8')
css = css_path.read_text(encoding='utf-8').strip()
start = '/* DEBUT THEME IVOIRE CHAMPAGNE */'
end = '/* FIN THEME IVOIRE CHAMPAGNE */'
if html.count('</style>') != 1 or html.count('<script>') != 1:
    raise SystemExit('Structure HTML inattendue. Modification interrompue.')
if not all(x in html for x in ('getAuthClient', 'startRealtime', 'googleLogin', 'appleLogin', 'facebookLogin')):
    raise SystemExit('Fonction essentielle introuvable. Modification interrompue.')
original_js = html.split('<script>', 1)[1]
if start in html:
    if end not in html:
        raise SystemExit('Bloc de thème incomplet.')
    html = html[:html.index(start)] + html[html.index(end) + len(end):]
block = '\n' + start + '\n' + css + '\n' + end + '\n'
html = html.replace('</style>', block + '</style>', 1)
html = html.replace('content="#11100e"', 'content="#f7f3ec"', 1)
if html.split('<script>', 1)[1] != original_js:
    raise SystemExit('Le JavaScript a changé : abandon.')
html_path.write_text(html, encoding='utf-8')
print('Thème Ivoire & Champagne intégré à index.html sans modification du JavaScript.')
