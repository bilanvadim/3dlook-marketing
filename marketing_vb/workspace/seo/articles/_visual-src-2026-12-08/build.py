import re, sys, subprocess, os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
def inline(html):
    def rep(m):
        name=m.group(1); cls=m.group(2) or ''
        svg=open(os.path.join(HERE,'icons',name+'.svg')).read()
        svg=re.sub(r'<!--.*?-->','',svg,flags=re.S)
        svg=svg.replace('<svg','<svg class="ic '+cls+'"',1)
        return svg
    return re.sub(r'<i data-i="([a-z0-9-]+)"(?: class="([^"]*)")?></i>',rep,html)
for name in sys.argv[1:]:
    src=os.path.join(HERE,name+'.html')
    out=os.path.join(HERE,'_build',name+'.html'); os.makedirs(os.path.dirname(out),exist_ok=True)
    html=inline(open(src).read()).replace('href="common.css"','href="../common.css"').replace('src="assets/','src="../assets/').replace("url(assets/","url(../assets/").replace('src="3dlook','src="../3dlook')
    open(out,'w').write(html)
    png=os.path.join(HERE,'_build',name+'.png')
    m=re.search(r'<meta name="size" content="(\d+)x(\d+)"',html); W,H=(m.group(1),m.group(2)) if m else ('1774','1158')
    subprocess.run(['google-chrome','--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=%s,%s'%(W,H),'--virtual-time-budget=4000','--allow-file-access-from-files','--screenshot='+png,'file://'+out],capture_output=True)
    im=Image.open(png); print(name,im.size)
