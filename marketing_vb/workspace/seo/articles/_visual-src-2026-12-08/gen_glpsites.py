H=930; src_h=1803; src_w=756; s=H/src_h; W=src_w*s; top=120; cx=520; x0=cx-W/2
def X(x): return x0+x*s
def Y(y): return top+y*s
sites=[('Upper arm',600,577,678,0.42,'R'),('Waist',725,175,579,0.24,'L'),('Hips',900,157,597,0.22,'R'),('Thigh',1150,182,363,0.32,'L')]
rings='';pills=''
for lab,y,l,r,k,side in sites:
    yy=Y(y); xl=X(l)-3; xr=X(r)+3; c=(xl+xr)/2; rx=(xr-xl)/2; ry=rx*k
    d=f'M {xl:.1f} {yy:.1f} A {rx:.1f} {ry:.1f} 0 0 0 {xr:.1f} {yy:.1f}'
    rings+=f'<path d="{d}" stroke="url(#rg)" stroke-width="8" fill="none" filter="url(#glow)"/><path d="{d}" stroke="url(#rg2)" stroke-width="2.4" fill="none"/>'
    ly=yy+ry*0.6
    if side=='R':
        sx=xr+2; ex=X(756)+40 if lab!='Upper arm' else X(756)+40
        pills+=f'<div class="dglass site" style="left:{ex:.0f}px;top:{ly-31:.0f}px"><span class="dot"></span>{lab}</div>'
        rings+=f'<path d="M {sx:.0f} {ly:.0f} L {ex:.0f} {ly:.0f}" stroke="#8A9CFF" stroke-width="4" stroke-dasharray="10 7" opacity="1"/>'
    else:
        sx=xl-2; ex=X(0)-40
        pills+=f'<div class="dglass site r" style="left:{ex-224:.0f}px;top:{ly-31:.0f}px"><span class="dot"></span>{lab}</div>'
        rings+=f'<path d="M {sx:.0f} {ly:.0f} L {ex:.0f} {ly:.0f}" stroke="#8A9CFF" stroke-width="4" stroke-dasharray="10 7" opacity="1"/>'
img=f'<img class="fig" src="assets/glp-silhouette-neutral.png" style="left:{x0:.0f}px;top:{top}px;height:{H}px">'
html=open('glp-sites.tpl.html').read().replace('{{IMG}}',img).replace('{{RINGS}}',rings).replace('{{PILLS}}',pills)
open('glp-sites.html','w').write(html)
