# Weight-loss refresh cover (2026-12-21): two different members (G29, G31), no before/after (G30),
# one waist ring each, and an illustrative weight-vs-waist trend panel without numbers.
# Writes wl-cover-sky.html (1774x1158, light blue background, final cover chosen by Asselya 2026-12-21) from
# wl-cover-sky.tpl.html. Everything sits inside the hub feed's centred 2.04:1 strip (y 144-1014).
# wl-cover-sky-og.html (1200x630) is a static page. Ring ends come from the alpha masks.
import numpy as np
from PIL import Image

def seg(f, y, mid):
    a = np.array(Image.open('assets/' + f))[:, :, 3][y] > 128
    xs = np.where(a)[0]; segs = []; st = xs[0]
    for i in range(1, len(xs)):
        if xs[i] != xs[i-1] + 1: segs.append((st, xs[i-1])); st = xs[i]
    segs.append((st, xs[-1]))
    return [s for s in segs if s[0] <= mid <= s[1]][0]

FIGS = [('fit-baseline.png', 649, 1877, 640, 324), ('glp-base2.png', 756, 1803, 720, 378)]

def figures(H, top, centers):
    imgs = rings = ''
    for (f, w, h, wy, mid), cx in zip(FIGS, centers):
        s = H / h; W = w * s; x0 = cx - W / 2
        imgs += f'<img class="fig" src="assets/{f}" style="left:{x0:.0f}px;top:{top}px;height:{H}px">'
        l, r = seg(f, wy, mid); xl = x0 + l * s; xr = x0 + r * s
        rx = (xr - xl) / 2 + 4; c = (xl + xr) / 2; ry = rx * 0.24; y = top + wy * s
        d = f'M {c-rx:.1f} {y:.1f} A {rx:.1f} {ry:.1f} 0 0 0 {c+rx:.1f} {y:.1f}'
        rings += f'<path d="{d}" stroke="url(#rg)" stroke-width="5" fill="none" filter="url(#glow)"/><path d="{d}" stroke="#fff" stroke-opacity=".9" stroke-width="2.2" fill="none"/>'
    return imgs, rings

def chart(w, h, pad):
    # five check-ins; weight nearly flat with a small weekly wobble, waist falling steadily. No values.
    n = 5; xs = [pad + i * (w - 2 * pad) / (n - 1) for i in range(n)]
    wt = [0.10, 0.07, 0.11, 0.08, 0.10]; ws = [0.36, 0.50, 0.63, 0.75, 0.86]
    yy = lambda v: pad * 0.6 + v * (h - pad * 2.4)
    pts = lambda vs: ' '.join(f'{x:.0f},{yy(v):.0f}' for x, v in zip(xs, vs))
    grid = ''.join(f'<line x1="{x:.0f}" y1="{pad*0.4:.0f}" x2="{x:.0f}" y2="{h-pad*1.4:.0f}" stroke="rgba(255,255,255,.14)" stroke-width="2"/>' for x in xs)
    dots = lambda vs, col: ''.join(f'<circle cx="{x:.0f}" cy="{yy(v):.0f}" r="9" fill="{col}"/>' for x, v in zip(xs, vs))
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{grid}'
            f'<polyline points="{pts(wt)}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linejoin="round"/>{dots(wt,"#FFFFFF")}'
            f'<polyline points="{pts(ws)}" fill="none" stroke="#8A9CFF" stroke-width="6" stroke-linejoin="round"/>{dots(ws,"#8A9CFF")}'
            + ''.join(f'<text x="{x:.0f}" y="{h-4:.0f}" text-anchor="middle" font-size="26" font-weight="500" fill="#D8DEFF" font-family="Satoshi">{i+1}</text>' for i, x in enumerate(xs)) + '</svg>')

def light(svg):
    return (svg.replace('rgba(255,255,255,.14)', '#E6E1D8').replace('stroke="#FFFFFF"', 'stroke="#050F40"')
               .replace('fill="#FFFFFF"', 'fill="#050F40"').replace('#8A9CFF', '#143DFF').replace('fill="#D8DEFF"', 'fill="#5B5446"'))

imgs, rings = figures(790, 178, [1180, 1540])
rings = rings.replace('stroke="#fff" stroke-opacity=".9"', 'stroke="#143DFF" stroke-opacity=".95"').replace('url(#rg)', '#143DFF')
html = open('wl-cover-sky.tpl.html').read().replace('{{IMGS}}', imgs).replace('{{RINGS}}', rings).replace('{{CHART}}', light(chart(692, 204, 30)))
open('wl-cover-sky.html', 'w').write(html)
print('ok')
