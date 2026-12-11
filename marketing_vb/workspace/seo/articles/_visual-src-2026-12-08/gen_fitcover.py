H=880
src_h=1877; src_w=649; s=H/src_h; W=src_w*s
top=104
# 2026-12-10: check-in figure = fit-checkin.png (warp_waist.py, waist ~13% narrower than baseline);
# ring ends are read from each figure's alpha mask at the waist line.
import numpy as np
from PIL import Image
def torso(f, y=665):
    a = np.array(Image.open('assets/' + f))[:, :, 3][y] > 128
    xs = np.where(a)[0]; segs = []; st = xs[0]
    for i in range(1, len(xs)):
        if xs[i] != xs[i-1] + 1: segs.append((st, xs[i-1])); st = xs[i]
    segs.append((st, xs[-1]))
    return [sg for sg in segs if sg[0] <= 324 <= sg[1]][0]
figs=[('fit-baseline.png',1010,torso('fit-baseline.png'),'Baseline','Week 0'),('fit-checkin.png',1385,torso('fit-checkin.png'),'Check-in','Week 6')]
waist_y=665*s+top
imgs='';rings='';chips=''
for f,cx,(l,r),lab,wk in figs:
    x0=cx-W/2
    imgs+=f'<img class="fig" src="assets/{f}" style="left:{x0:.0f}px;top:{top}px;height:{H}px">'
    xl=x0+l*s; xr=x0+r*s; rx=(xr-xl)/2+5; c=(xl+xr)/2; ry=rx*0.24
    rings+=f'<path d="M {c-rx:.1f} {waist_y:.1f} A {rx:.1f} {ry:.1f} 0 0 0 {c+rx:.1f} {waist_y:.1f}" stroke="url(#rg)" stroke-width="5" fill="none" filter="url(#glow)"/>'
    rings+=f'<path d="M {c-rx:.1f} {waist_y:.1f} A {rx:.1f} {ry:.1f} 0 0 0 {c+rx:.1f} {waist_y:.1f}" stroke="url(#rg2)" stroke-width="2.2" fill="none"/>'
    chips+=f'<div class="dglass tag" style="left:{cx-105:.0f}px;top:{top+H+26:.0f}px"><b>{lab}</b><span>{wk}</span></div>'
    if lab=='Baseline': bx=c+rx+4; by=waist_y+ry*0.55
    else: cx2=c-rx-4; cy2=waist_y+ry*0.55
mid=(bx+cx2)/2
lines=f'<path d="M {bx:.0f} {by:.0f} L {mid-75:.0f} {waist_y+ry*0.9:.0f}" stroke="#B1BDFF" stroke-width="2" stroke-dasharray="5 6" fill="none" opacity=".9"/><path d="M {cx2:.0f} {cy2:.0f} L {mid+75:.0f} {waist_y+ry*0.9:.0f}" stroke="#B1BDFF" stroke-width="2" stroke-dasharray="5 6" fill="none" opacity=".9"/>'
pill=f'<div class="dglass waist" style="left:{mid-75:.0f}px;top:{waist_y+ry*0.9-31:.0f}px"><i data-i="ruler"></i>Waist</div>'
html=open('fit-cover.tpl.html').read().replace('{{IMGS}}',imgs).replace('{{RINGS}}',rings+lines).replace('{{CHIPS}}',chips+pill)
open('fit-cover.html','w').write(html)
