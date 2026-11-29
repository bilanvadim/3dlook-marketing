import cv2, numpy as np, json, sys
def opening_mask(im, seed, roi, dark=70):
    x0,y0,x1,y1=roi
    g=cv2.cvtColor(im[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY)
    p=(g>dark).astype(np.uint8); p=cv2.erode(p,np.ones((3,3),np.uint8))
    n,lab=cv2.connectedComponents(p,connectivity=4)
    m=(lab==lab[seed[1]-y0,seed[0]-x0]).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((3,3),np.uint8))
    full=np.zeros(im.shape[:2],np.uint8); full[y0:y1,x0:x1]=m
    cs,_=cv2.findContours(full,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea); hull=cv2.convexHull(c)
    filled=np.zeros_like(full); cv2.drawContours(filled,[hull],-1,255,-1)
    return filled
def fit_quad(mask, tol_deg=4):
    cs,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea).reshape(-1,2).astype(float)
    (cx,cy),(w,h),ang=cv2.minAreaRect(c.astype(np.float32))
    th=np.deg2rad(ang); u=np.array([np.cos(th),np.sin(th)]); v=np.array([-u[1],u[0]])
    N=len(c); k=6
    tang=c[(np.arange(N)+k)%N]-c[(np.arange(N)-k)%N]; tang/=np.linalg.norm(tang,axis=1,keepdims=True)+1e-9
    cen=np.array([cx,cy]); groups={}
    for dirv,other in ((u,v),(v,u)):
        par=np.abs(tang@dirv)>np.cos(np.deg2rad(tol_deg))
        side=np.sign((c-cen)@other)
        for s in (-1,1):
            sel=c[par&(side==s)]
            groups[(tuple(dirv),s)]=sel
    lines=[]
    for key,sel in groups.items():
        vx,vy,x,y=cv2.fitLine(sel.astype(np.float32),cv2.DIST_HUBER,0,0.01,0.01).ravel()
        lines.append((np.array([x,y]),np.array([vx,vy]),key))
    # intersect lines of u-dir with lines of v-dir
    ul=[l for l in lines if l[2][0]==tuple(u)]; vl=[l for l in lines if l[2][0]==tuple(v)]
    pts=[]
    for a in ul:
        for b in vl:
            A=np.array([a[1],-b[1]]).T; t=np.linalg.solve(A,b[0]-a[0]); pts.append(a[0]+t[0]*a[1])
    pts=np.array(pts)
    # order around centre: start top-left-ish later by caller
    ang2=np.arctan2(pts[:,1]-cy,pts[:,0]-cx); pts=pts[np.argsort(ang2)]
    return pts, [len(g) for g in groups.values()]
if __name__=='__main__':
    im=cv2.imread(sys.argv[1]); seed=list(map(int,sys.argv[2].split(','))); roi=list(map(int,sys.argv[3].split(',')))
    m=opening_mask(im,seed,roi,int(sys.argv[4])); cv2.imwrite(sys.argv[5],m)
    q,cnt=fit_quad(m); print(json.dumps(q.round(1).tolist()),cnt)
