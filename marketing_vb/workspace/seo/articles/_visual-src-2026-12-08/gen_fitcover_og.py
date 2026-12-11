"""og:image / social version of the fitness cover, 1200x630 (2026-12-10): everything that must survive
the 1.91:1 (LinkedIn) and 2:1 (X) crops sits at least 30 px from the edges. Writes fit-cover-og.html."""
import numpy as np
from PIL import Image
def torso(f, y=665):
    a = np.array(Image.open('assets/' + f))[:, :, 3][y] > 128
    xs = np.where(a)[0]; segs = []; st = xs[0]
    for i in range(1, len(xs)):
        if xs[i] != xs[i-1] + 1: segs.append((st, xs[i-1])); st = xs[i]
    segs.append((st, xs[-1]))
    return [sg for sg in segs if sg[0] <= 324 <= sg[1]][0]
H = 486; src_h = 1877; src_w = 649; s = H / src_h; W = src_w * s
top = 34
figs = [('fit-baseline.png', 790, torso('fit-baseline.png'), 'Baseline', 'Week 0'),
        ('fit-checkin.png', 1036, torso('fit-checkin.png'), 'Check-in', 'Week 6')]
waist_y = 665 * s + top
imgs = ''; rings = ''; chips = ''
for f, cx, (l, r), lab, wk in figs:
    x0 = cx - W / 2
    imgs += f'<img class="fig" src="assets/{f}" style="left:{x0:.0f}px;top:{top}px;height:{H}px">'
    xl = x0 + l * s; xr = x0 + r * s; rx = (xr - xl) / 2 + 3; c = (xl + xr) / 2; ry = rx * 0.24
    for st, sw, extra in (('url(#rg)', 3.4, ' filter="url(#glow)"'), ('url(#rg2)', 1.6, '')):
        rings += f'<path d="M {c-rx:.1f} {waist_y:.1f} A {rx:.1f} {ry:.1f} 0 0 0 {c+rx:.1f} {waist_y:.1f}" stroke="{st}" stroke-width="{sw}" fill="none"{extra}/>'
    chips += f'<div class="dglass tag" style="left:{cx-75:.0f}px;top:{top+H+8:.0f}px"><b>{lab}</b><span>{wk}</span></div>'
    if lab == 'Baseline': bx = c + rx + 3; by = waist_y + ry * 0.55
    else: cx2 = c - rx - 3; cy2 = waist_y + ry * 0.55
mid = (bx + cx2) / 2
lines = (f'<path d="M {bx:.0f} {by:.0f} L {mid-54:.0f} {waist_y+ry*0.9:.0f}" stroke="#B1BDFF" stroke-width="1.5" stroke-dasharray="4 5" fill="none" opacity=".9"/>'
         f'<path d="M {cx2:.0f} {cy2:.0f} L {mid+54:.0f} {waist_y+ry*0.9:.0f}" stroke="#B1BDFF" stroke-width="1.5" stroke-dasharray="4 5" fill="none" opacity=".9"/>')
pill = f'<div class="dglass waist" style="left:{mid-54:.0f}px;top:{waist_y+ry*0.9-23:.0f}px"><i data-i="ruler"></i>Waist</div>'
html = open('fit-cover-og.tpl.html').read().replace('{{IMGS}}', imgs).replace('{{RINGS}}', rings + lines).replace('{{CHIPS}}', chips + pill)
open('fit-cover-og.html', 'w').write(html)
