#!/usr/bin/env python3
"""Single-file build of homepage v5.1: fonts, images and hero data inlined (three.js stays on jsDelivr)."""
import base64, json, re, sys, os
src, out = sys.argv[1], sys.argv[2]
D = os.path.dirname(src)
s = open(src, encoding='utf-8').read()
uri = lambda p, mime: f'data:{mime};base64,' + base64.b64encode(open(os.path.join(D, p), 'rb').read()).decode()
# fonts
s = re.sub(r'<link rel="preload" href="fonts/[^"]+"[^>]*>\n?', '', s)
s = re.sub(r'url\((fonts/[^)]+\.otf)\)', lambda m: 'url(' + uri(m.group(1), 'font/otf') + ')', s)
# logo marquee builds its src from a name
logos = {f[:-5]: uri('a/' + f, 'image/webp') for f in os.listdir(os.path.join(D, 'a')) if f.startswith('logo-')}
n = s.count('src="a/${f}.webp"'); assert n == 1, n
s = s.replace('src="a/${f}.webp"', 'src="${LOGO[f]}"')
s = s.replace('  const one = d =>', '  const LOGO = ' + json.dumps(logos) + ';\n  const one = d =>', 1)
# every other image path
s = re.sub(r'(?<![\w/])a/([\w.-]+\.webp)', lambda m: uri('a/' + m.group(1), 'image/webp'), s)
# hero data
old = "fetch('hero-girl-v6.json').then(r => { if (!r.ok) throw new Error('hero data ' + r.status); return r.json(); })"
assert s.count(old) == 1
s = s.replace(old, 'Promise.resolve(' + open(os.path.join(D, 'hero-girl-v6.json'), encoding='utf-8').read() + ')')
left = re.findall(r'(?:src|href)="(?!https?:|data:|#|mailto:)[^"]+"', s)
print('relative refs left:', left[:10])
open(out, 'w', encoding='utf-8').write(s)
print(out, round(len(s) / 1e6, 2), 'MB')
