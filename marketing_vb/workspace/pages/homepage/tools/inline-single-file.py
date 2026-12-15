#!/usr/bin/env python3
"""Single-file build of the homepage (v5.1+): fonts, images, hero data and the 3D models inlined (three.js stays on jsDelivr).
v5.6: woff2 fonts; the dot girl for desktop and the lighter one for phones both inlined (the page picks one)."""
import base64, json, re, sys, os
src, out = sys.argv[1], sys.argv[2]
D = os.path.dirname(src)
s = open(src, encoding='utf-8').read()
uri = lambda p, mime: f'data:{mime};base64,' + base64.b64encode(open(os.path.join(D, p), 'rb').read()).decode()
# fonts
s = re.sub(r'<link rel="preload" href="fonts/[^"]+"[^>]*>\n?', '', s)
s = re.sub(r'url\((fonts/[^)]+\.otf)\)', lambda m: 'url(' + uri(m.group(1), 'font/otf') + ')', s)
s = re.sub(r'url\((fonts/[^)]+\.woff2)\)', lambda m: 'url(' + uri(m.group(1), 'font/woff2') + ')', s)
# logo marquee builds its src from a name
logos = {f[:-5]: uri('a/' + f, 'image/webp') for f in os.listdir(os.path.join(D, 'a')) if f.startswith('logo-')}
n = s.count('src="a/${f}.webp"'); assert n == 1, n
s = s.replace('src="a/${f}.webp"', 'src="${LOGO[f]}"')
s = s.replace('  const one = d =>', '  const LOGO = ' + json.dumps(logos) + ';\n  const one = d =>', 1)
# every other image path
s = re.sub(r'(?<![\w/])a/([\w.-]+\.webp)', lambda m: uri('a/' + m.group(1), 'image/webp'), s)
# hero data and the 3D models (v5.6): the page reads them from DATA / MODEL when they are set
old = "  const DATA = null, MODEL = {};"
assert s.count(old) == 1
data = open(os.path.join(D, 'hero-girl-dots.json'), encoding='utf-8').read()
models = {f: base64.b64encode(open(os.path.join(D, f), 'rb').read()).decode() for f in ('hero-girl-dots.glb', 'hero-girl-dots-m.glb')}
s = s.replace(old, '  const DATA = ' + data + ', MODEL = ' + json.dumps(models) + ';')
left = re.findall(r'(?:src|href)="(?!https?:|data:|#|mailto:)[^"]+"', s)
print('relative refs left:', left[:10])
open(out, 'w', encoding='utf-8').write(s)
print(out, round(len(s) / 1e6, 2), 'MB')
