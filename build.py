#!/usr/bin/env python3
"""Erzeugt aus index.html die Ein-Datei-Version wetter-eine-datei.html (Icon und Schrift eingebettet)."""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def data_uri(name, mime):
    return f'data:{mime};base64,' + base64.b64encode((ROOT / name).read_bytes()).decode()


def replace_once(html, pattern, new):
    html, n = re.subn(pattern, lambda _: new, html)
    if n != 1:
        raise SystemExit(f'Abbruch: Muster {n}-mal statt einmal gefunden: {pattern}')
    return html


html = (ROOT / 'index.html').read_text(encoding='utf-8')
html = replace_once(html, r'<link rel="manifest"[^\n]*\n', '')
html = replace_once(html, r'<link rel="preload"[^\n]*\n', '')
html = replace_once(html, r"if\('serviceWorker'in navigator[^\n]*\n", '')
html = replace_once(html, r'(?<=href=")icon-180\.png(?=")', data_uri('icon-180.png', 'image/png'))
html = replace_once(html, r'(?<=url\()fonts/figtree-latin\.woff2(?=\))', data_uri('fonts/figtree-latin.woff2', 'font/woff2'))
html = replace_once(html, r'(?<=url\()fonts/bagel-fat-one-latin\.woff2(?=\))', data_uri('fonts/bagel-fat-one-latin.woff2', 'font/woff2'))
html = replace_once(html, r'(?<=href=")icon-192\.png(?=")', data_uri('icon-192.png', 'image/png'))
(ROOT / 'wetter-eine-datei.html').write_text(html, encoding='utf-8')
print('wetter-eine-datei.html erzeugt')
