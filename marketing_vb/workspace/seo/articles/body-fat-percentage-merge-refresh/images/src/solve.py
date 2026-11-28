import sys, json; sys.path.insert(0,'.')
import mhbody as mb
B = mb.Builder(sys.argv[1])
PLAN = {
 'male':   (178, [(10,0.80),(12,0.70),(15,0.55),(20,0.45),(25,0.30),(30,0.20)]),
 'female': (164, [(15,1.00),(20,0.75),(25,0.55),(30,0.42),(35,0.30)]),
}
def bf(g,mu,w,h):
    v=B.build(g,mu,w,h); m=mb.measures(v,B.f,B.used,g); return mb.navy_bf(m,g), m
out=[]
for g,(h,levels) in PLAN.items():
    for target,mu in levels:
        grid=[-0.3+0.1*i for i in range(17)]   # -0.3 .. 1.3
        vals=[bf(g,mu,w,h)[0] for w in grid]
        k=next((i for i in range(len(grid)-1) if vals[i]<=target<=vals[i+1]),None)
        if k is None: print(g,target,'mu',mu,'OUT OF RANGE',[round(x,1) for x in vals]); continue
        lo,hi=grid[k],grid[k+1]
        for _ in range(16):
            mid=(lo+hi)/2; fm,_=bf(g,mu,mid,h)
            (lo,hi)=(mid,hi) if fm<target else (lo,mid)
        w=(lo+hi)/2; f,m=bf(g,mu,w,h)
        r={'gender':g,'level':target,'muscle':mu,'weight':round(w,4),'navy_bf':round(f,2),'height_cm':h,
           'neck_cm':round(m['neck'][0],1),'waist_cm':round(m['waist'][0],1),'hip_cm':round(m['hip'][0],1)}
        out.append(r); print(r)
json.dump(out,open('levels.json','w'),indent=1)
