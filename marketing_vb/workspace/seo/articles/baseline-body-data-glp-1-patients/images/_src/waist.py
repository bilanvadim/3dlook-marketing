from cover import shot
import math
S=1.56;CX=560;Y0=182;yo=40
RIB,CR=214,308;MID=(RIB+CR)/2
Y=lambda y:Y0+(y-yo)*S
body='M150,-20 C152,40 146,90 140,130 C134,170 124,205 122,238 C121,268 128,290 136,316 C148,356 170,400 174,452 C177,505 170,560 160,640 L22,640 C18,590 14,550 0,522'
def mir(d): # mirror path x
    import re
    return re.sub(r'(-?[\d.]+),(-?[\d.]+)',lambda m:f'{-float(m[1]):g},{m[2]}',d)
def both(d,**k):
    a=' '.join(f'{x.replace("_","-")}="{v}"' for x,v in k.items());return f'<path d="{d}" {a}/><path d="{mir(d)}" {a}/>'
full=body+' '
# closed silhouette
pts='M150,-20 C152,40 146,90 140,130 C134,170 124,205 122,238 C121,268 128,290 136,316 C148,356 170,400 174,452 C177,505 170,560 160,640 L20,640 C17,590 13,550 0,522 C-13,550 -17,590 -20,640 L-160,640 C-170,560 -177,505 -174,452 C-170,400 -148,356 -136,316 C-128,290 -121,268 -122,238 C-124,205 -134,170 -140,130 C-146,90 -152,40 -150,-20 Z'
bone='#C3C9D8';be='#9BA4BC'
ribs=''
for i,(ly,mx,my) in enumerate([(-8,14,40),(24,18,66),(56,30,88),(88,46,112),(120,63,138),(152,80,166)]):
    lx=122-0.0*i-(3 if i>3 else 0)
    ribs+=both(f'M{lx},{ly} C{lx+4},{ly+34} {mx+44},{my+18} {mx},{my}',fill='none',stroke=bone,stroke_width=11,stroke_linecap='round')
# last palpable (10th) rib, lower margin at RIB on the flank
ribs+=both(f'M116,182 C117,196 112,207 105,{RIB-6} C98,206 95,199 92,190',fill='none',stroke=be,stroke_width=12,stroke_linecap='round',stroke_linejoin='round')
ribs+=both('M8,48 C24,72 58,120 92,190',fill='none',stroke=bone,stroke_width=7,stroke_linecap='round')
ribs+=f'<rect x="-9" y="-30" width="18" height="92" rx="8" fill="{bone}"/>'
sp=''.join(f'<rect x="{-17-i*.8}" y="{104+i*36}" width="{34+i*1.6}" height="27" rx="7" fill="{bone}" opacity=".75"/>' for i in range(6))
pel=both(f'M22,334 C36,316 60,{CR} 88,{CR} C108,{CR} 122,318 126,338 C126,352 116,362 114,378 C113,392 118,402 112,418 C104,434 88,436 78,432 C62,428 48,398 34,382 C26,372 20,352 22,334 Z',fill=bone)
pel+=both(f'M40,321 C54,{CR+3} 72,{CR} 88,{CR} C106,{CR} 120,317 125,334',fill='none',stroke=be,stroke_width=9,stroke_linecap='round')
pel+=both('M84,428 C70,452 40,452 8,456 M92,432 C92,470 62,494 44,488 C28,480 18,466 8,462',fill='none',stroke=bone,stroke_width=13,stroke_linecap='round')
pel+=f'<path d="M-26,332 L26,332 C24,366 12,392 0,402 C-12,392 -24,366 -26,332 Z" fill="{bone}"/>'
pel+=both('M112,418 L134,436',stroke=bone,stroke_width=22,stroke_linecap='round')+both('M140,446 C134,500 122,570 112,660',fill='none',stroke=bone,stroke_width=21,stroke_linecap='round')+both('M104,414 a1,1 0 0 0 .1,.1',stroke=bone,stroke_width=40,stroke_linecap='round')
def tape(y,hw,c):
    n=''.join(f'<path d="M{x},{y+13*(1-(x/hw)**2)-8} v7" stroke="#fff" stroke-width="1.6" opacity=".85"/>' for x in range(int(-hw)+12,int(hw)-8,9))
    return f'<path d="M{-hw},{y} Q0,{y+26} {hw},{y}" fill="none" stroke="{c}" stroke-width="16"/>{n}'
WHO,NIH='#143DFF','#B4234A'
svg=f'''<svg width=1200 height=1200 viewBox="0 0 1200 1200" style="position:absolute;left:0;top:0"><defs><clipPath id=c><path d="{pts}"/></clipPath>
<linearGradient id=g x1=0 x2=1><stop offset=0 stop-color="#DDE1EB"/><stop offset=.3 stop-color="#F3F5F9"/><stop offset=.65 stop-color="#F3F5F9"/><stop offset=1 stop-color="#D8DDE8"/></linearGradient>
<linearGradient id="f" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".09" stop-color="#fff"/><stop offset=".68" stop-color="#fff"/><stop offset=".93" stop-color="#000"/></linearGradient>
<mask id=m><rect x="0" y="182" width="1200" height="800" fill="url(#f)"/></mask></defs>
<g mask="url(#m)"><g transform="translate({CX},{Y0-yo*S}) scale({S})"><path d="{pts}" fill="url(#g)" stroke="#AEB6C9" stroke-width="2.4"/><g clip-path="url(#c)">{sp}{ribs}{pel}</g></g></g>
<g transform="translate({CX},{Y0-yo*S}) scale({S})">{tape(MID,124,WHO)}{tape(CR,134,NIH)}</g>
<g stroke="#4A5068" stroke-width="3" fill="none"><path d="M330,{Y(RIB)} H{CX-105*S}" stroke-dasharray="3 8" stroke-linecap="round"/><path d="M330,{Y(CR)} H{CX-136*S}" stroke-dasharray="3 8" stroke-linecap="round"/></g>
<g fill="#fff" stroke="#050F40" stroke-width="5"><circle cx="{CX-105*S}" cy="{Y(RIB)}" r="9"/><circle cx="{CX-88*S}" cy="{Y(CR)+16}" r="9"/></g>
<path d="M{CX+126*S},{Y(MID)} H796" stroke="{WHO}" stroke-width="5"/><path d="M{CX+136*S},{Y(CR)} H796" stroke="{NIH}" stroke-width="5"/></svg>'''
h=f'''<meta charset=utf8><style>*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:1200px;font-family:Satoshi;color:#050F40;background:linear-gradient(160deg,#fff 0%,#F3F4F8 100%);position:relative;overflow:hidden}}
h1{{position:absolute;left:60px;top:58px;font-size:62px;letter-spacing:-.02em;font-weight:700}}.t{{position:absolute}}.lb{{width:262px;font-size:35px;font-weight:500;line-height:1.16;color:#2C3154;text-align:right}}
.p b{{display:block;font-size:46px;font-weight:700;letter-spacing:-.01em}}.p{{width:350px;font-size:36px;line-height:1.2;font-weight:500}}
.ft{{position:absolute;left:60px;right:60px;top:950px;height:128px;border-radius:26px;background:#050F40;color:#fff;font-size:39px;font-weight:700;line-height:1.24;display:flex;align-items:center;justify-content:center;text-align:center}}
.d{{position:absolute;left:60px;right:60px;top:1104px;font-size:27px;font-weight:500;color:#4A5068;text-align:center;line-height:1.3}}</style>
<h1>Same person, two waist protocols</h1>{svg}
<div class="t lb" style="left:54px;top:{Y(RIB)-42}px">Last palpable<br>rib</div><div class="t lb" style="left:54px;top:{Y(CR)-22}px">Top of the hip bone (iliac crest)</div>
<div class="t p" style="left:812px;top:{Y(MID)-152}px"><b style="color:{WHO}">WHO</b>Midpoint between rib and hip bone</div><div class="t p" style="left:812px;top:{Y(CR)-14}px"><b style="color:{NIH}">NIH</b>Top of the hip bone</div>
<div class=ft>NIH read higher on average:<br>2.2 cm in women, 0.8 cm in men</div><div class=d>Source: Statistics Canada, 2009 to 2011 survey.<br>Simplified illustration, not to scale.</div>'''
shot(h,1200,1200,'waist.png')
from PIL import Image
im=Image.open('waist.png');im.resize((343,343),Image.LANCZOS).save('waist343.png')
