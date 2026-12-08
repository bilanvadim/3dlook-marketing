H=880
src_h=1877; src_w=649; s=H/src_h; W=src_w*s
top=104
figs=[('fit-baseline.png',1010,(187,467),'Baseline','Week 0'),('fit-base.png',1385,(194,459),'Check-in','Week 6')]
waist_y=665*s+top
imgs='';rings='';chips=''
for f,cx,(l,r),lab,wk in figs:
    x0=cx-W/2
    imgs+=f'<img class="fig" src="assets/{f}" style="left:{x0:.0f}px;top:{top}px;height:{H}px">'
    xl=x0+l*s; xr=x0+r*s; rx=(xr-xl)/2+5; c=(xl+xr)/2; ry=rx*0.24
    rings+=f'<path d="M {c-rx:.1f} {waist_y:.1f} A {rx:.1f} {ry:.1f} 0 0 0 {c+rx:.1f} {waist_y:.1f}" stroke="url(#rg)" stroke-width="5" fill="none" filter="url(#glow)"/>'
    rings+=f'<path d="M {c-rx:.1f} {waist_y:.1f} A {rx:.1f} {ry:.1f} 0 0 0 {c+rx:.1f} {waist_y:.1f}" stroke="url(#rg2)" stroke-width="2.2" fill="none"/>'
    chips+=f'<div class="dglass tag" style="left:{cx-100:.0f}px;top:{top+H+26:.0f}px"><b>{lab}</b><span>{wk}</span></div>'
    if lab=='Baseline': bx=c+rx+4; by=waist_y+ry*0.55
    else: cx2=c-rx-4; cy2=waist_y+ry*0.55
mid=(bx+cx2)/2
lines=f'<path d="M {bx:.0f} {by:.0f} L {mid-62:.0f} {waist_y+ry*0.9:.0f}" stroke="#B1BDFF" stroke-width="2" stroke-dasharray="5 6" fill="none" opacity=".9"/><path d="M {cx2:.0f} {cy2:.0f} L {mid+62:.0f} {waist_y+ry*0.9:.0f}" stroke="#B1BDFF" stroke-width="2" stroke-dasharray="5 6" fill="none" opacity=".9"/>'
pill=f'<div class="dglass waist" style="left:{mid-62:.0f}px;top:{waist_y+ry*0.9-28:.0f}px"><i data-i="ruler"></i>Waist</div>'
html=open('fit-cover.tpl.html').read().replace('{{IMGS}}',imgs).replace('{{RINGS}}',rings+lines).replace('{{CHIPS}}',chips+pill)
open('fit-cover.html','w').write(html)
