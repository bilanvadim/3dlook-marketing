rows=[('Processing status',None,None),('Timestamp','Mar 3, 2026 · 09:14','Jun 2, 2026 · 09:22'),('Scan ID','a7f3…2c91','d18e…7b40'),
('Weight · self-reported','212 lb','198 lb'),('Waist','43.5 in','41.8 in'),('Hips','45.2 in','44.1 in'),('Thigh','26.0 in','25.2 in'),('Upper arm','14.6 in','14.1 in'),
('Body fat % · estimate','34%','32%'),('Lean mass · estimate','139.9 lb','134.6 lb'),('Fat mass · estimate','72.1 lb','63.4 lb')]
def card(i,label):
    out=f'<div class="glass rec"><div class="rh"><div class="tile solid"><i data-i="clipboard-list"></i></div><div><div class="rt">{label}</div><div class="rs mute">GLP-1 progress record</div></div></div><div class="rows">'
    for name,a,b in rows:
        v=(a,b)[i]
        val='<span class="chip ok"><i data-i="circle-check"></i>Success</span>' if name=='Processing status' else f'<b>{v}</b>'
        out+=f'<div class="r"><span>{name}</span>{val}</div>'
    return out+'</div></div>'
html=open('glp-entries.tpl.html').read().replace('{{A}}',card(0,'Entry · March')).replace('{{B}}',card(1,'Entry · June'))
open('glp-entries.html','w').write(html)
