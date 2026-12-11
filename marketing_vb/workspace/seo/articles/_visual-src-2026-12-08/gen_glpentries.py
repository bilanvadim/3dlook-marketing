# 2026-12-10 round (Asel): whole pounds that add up (140 + 72 = 212, 72/212 = 34%; 136 + 60 = 196, 60/196 = 31%);
# the 16 lb change splits 4 lb lean / 12 lb fat = 25% lean, in line with the canon average (SURMOUNT-1 DXA,
# ~25% of weight lost was lean), so the example does not suggest an unusual lean-loss share.
# Height added (identical in both entries); program-logged rows added (capture instructions version, manual
# fallback) so the "same capture protocol" badge is backed by what is visible. Dates: "Mar 3 · 09:14" format,
# the same as every other image of the three sets.
# 2026-12-11 round 3: timestamp + Scan ID in the header line; paired circumferences; 10 rows.
heads=[('Entry · March','Mar 3 · 09:14 · Scan ID a7f3…2c91'),('Entry · June','Jun 2 · 09:22 · Scan ID d18e…7b40')]
rows=[('Processing status',None,None,''),
('Height','5 ft 10 in','5 ft 10 in',''),('Weight · self-reported','212 lb','196 lb',''),('Waist · hips','43.5 · 45.0 in','41.5 · 43.5 in',''),('Thigh · upper arm','26.0 · 14.5 in','25.0 · 14.0 in',''),
('Body fat % · estimate','34%','31%',''),('Lean mass · estimate','140 lb','136 lb',''),('Fat mass · estimate','72 lb','60 lb',''),
('PG','','',''),('Capture instructions','v2','v2','pg'),('Manual fallback','No','No','pg')]
def card(i):
    label,sub=heads[i]
    out=f'<div class="ncard rec"><div class="rh"><div class="ntile"><i data-i="clipboard-list"></i></div><div><div class="rt">{label}</div><div class="rs">{sub}</div></div></div><div class="rows">'
    for name,a,b,cls in rows:
        if name=='PG':
            out+='<div class="pgh"><i data-i="settings-2"></i>Logged by the program</div>'; continue
        v=(a,b)[i]
        val='<span class="chip ok"><i data-i="circle-check"></i>Success</span>' if name=='Processing status' else f'<b>{v}</b>'
        out+=f'<div class="r {cls}"><span>{name}</span>{val}</div>'
    return out+'</div></div>'
html=open('glp-entries.tpl.html').read().replace('{{A}}',card(0)).replace('{{B}}',card(1))
open('glp-entries.html','w').write(html)
