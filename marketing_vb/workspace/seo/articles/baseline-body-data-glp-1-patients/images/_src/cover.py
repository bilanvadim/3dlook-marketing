import subprocess,base64
from PIL import Image
OPT={'stone':dict(bg='radial-gradient(1200px 900px at 72% 30%,#F6F1E9 0%,rgba(246,241,233,0) 70%),linear-gradient(135deg,#EEE7DC 0%,#DDD2C2 100%)',ink='#050F40',sub='#2C3154',logo='#000'),
'plum':dict(bg='radial-gradient(1200px 900px at 72% 30%,#EFE1E8 0%,rgba(239,225,232,0) 70%),linear-gradient(135deg,#E6D3DD 0%,#CDB2C2 100%)',ink='#2E0F2B',sub='#4C2B47',logo='#000'),
'graphite':dict(bg='radial-gradient(1200px 900px at 72% 32%,#6A6D74 0%,rgba(106,109,116,0) 70%),linear-gradient(135deg,#33353A 0%,#1F2024 100%)',ink='#FFFFFF',sub='#D9DBE0',logo='#fff')}
ic={'scale':'<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 9a5 5 0 0 1 8 0l-2 2.4h-4z"/>','tape':'<path d="M3 8h18v8H3z"/><path d="M7 8v3M11 8v4M15 8v3M19 8v4"/>','phone':'<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M12 18h.01"/>','cal':'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>'}
rows=[('scale','Weight','Scale'),('tape','Waist','Tape'),('phone','Body scan','Phone'),('cal','Timing','Before first dose')]
def html(o,og=False):
    c=OPT[o];R=''.join(f'<div class=r><svg viewBox="0 0 24 24">{ic[i]}</svg><b>{a}</b><span>{b}</span></div>' for i,a,b in rows)
    W,H=(1200,630) if og else (1774,1158)
    st='transform:scale(.6764);transform-origin:0 0;top:-76px;left:0;' if og else 'top:0;left:0;'
    return f'''<meta charset=utf8><style>*{{box-sizing:border-box;margin:0}}body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Satoshi;position:relative;background:{c['bg']}}}
.w{{position:absolute;width:1774px;height:1158px;{st}}}.o{{position:absolute;left:0;top:0;width:1774px}}
.l{{position:absolute;left:86px;top:192px;width:308px;height:62px;background:{c['logo']};-webkit-mask:url(logo_mask.png) center/100% 100%;mask-mode:luminance;mask-image:url(logo_mask.png);mask-size:100% 100%}}
h1{{position:absolute;left:96px;top:344px;font-weight:700;font-size:92px;line-height:1.04;letter-spacing:-.022em;color:{c['ink']}}}
p{{position:absolute;left:98px;top:664px;font-weight:500;font-size:37px;line-height:1.35;color:{c['sub']}}}
.c{{position:absolute;left:1262px;top:178px;width:430px;background:#fff;border-radius:28px;padding:28px 32px 14px;box-shadow:0 26px 60px rgba(20,16,30,.20)}}
.c h2{{font-size:35px;font-weight:700;color:#050F40;padding-bottom:18px;letter-spacing:-.01em}}
.r{{display:flex;align-items:center;height:69px;border-top:2px solid #ECEDF2;font-size:28px;color:#050F40}}.r svg{{width:30px;height:30px;margin-right:14px;fill:none;stroke:#143DFF;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}}.r b{{font-weight:700;flex:1;white-space:nowrap}}.r span{{font-weight:500;color:#4A5068;font-size:27px;white-space:nowrap}}</style>
<div class=w><img class=o src=obj.png><div class=l></div><h1>One Baseline<br>Protocol for<br>Every Patient</h1><p>Body data intake for<br>GLP-1 programs</p><div class=c><h2>Baseline record</h2>{R}</div></div>'''
def shot(h,W,H,out):
    open('_p.html','w').write(h)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--virtual-time-budget=3000',f'--window-size={W},{H+100}',f'--screenshot={out}','file:///home/claude/img/_p.html'],capture_output=True)
    Image.open(out).convert('RGB').crop((0,0,W,H)).save(out)
if __name__=='__main__':
    for o in OPT:
        shot(html(o),1774,1158,f'cover-{o}.png');shot(html(o,True),1200,630,f'og-{o}.png')
