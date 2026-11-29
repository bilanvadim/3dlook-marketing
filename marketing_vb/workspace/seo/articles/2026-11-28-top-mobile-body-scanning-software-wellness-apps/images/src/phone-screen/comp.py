import cv2, numpy as np, json, sys
def screen_region(im, roi, mode):
    x0,y0,x1,y1=roi
    sub=im[y0:y1,x0:x1].astype(np.int32)
    B,G,R=sub[...,0],sub[...,1],sub[...,2]; gray=(B+G+R)/3
    if mode=='bluewhite': m=((B>=R+2)&(gray>175))|((B>R+25)&(gray>90))
    else: m=(gray>215)&(np.abs(B-R)<18)
    m=(m*255).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea)
    full=np.zeros(im.shape[:2],np.uint8)
    cv2.drawContours(full,[cv2.convexHull(c)+[x0,y0]],-1,255,-1)
    return full
def composite(photo_path, out_path, quad, screen_png, roi, mode, grow=1.5, tint_strength=1.0, blur=0.45, ss=4, island=None, region_png=None, refl_amt=10):
    im=cv2.imread(photo_path)
    H,W=im.shape[:2]
    scr=cv2.imread(screen_png,cv2.IMREAD_UNCHANGED)
    if scr.shape[2]==3: scr=np.dstack([scr,np.full(scr.shape[:2],255,np.uint8)])
    # fill transparent corners with the screen's own edge colour so the photo's screen shape decides the outline
    a=scr[...,3:4].astype(np.float32)/255
    bgc=np.median(scr[scr[...,3]>250][:, :3].reshape(-1,3)[:2000],axis=0) if (scr[...,3]>250).any() else np.array([255,255,255])
    # edge colour from rows near top/bottom
    top=scr[int(scr.shape[0]*0.004)+2, scr.shape[1]//2,:3].astype(np.float32)
    bot=scr[-int(scr.shape[0]*0.01)-2, scr.shape[1]//2,:3].astype(np.float32)
    fillimg=np.zeros_like(scr[...,:3],np.float32)
    yy=np.linspace(0,1,scr.shape[0])[:,None,None]
    fillimg[:]=top*(1-yy)+bot*yy
    rgb=scr[...,:3].astype(np.float32)*a+fillimg*(1-a)
    h,w=rgb.shape[:2]
    src=np.float32([[0,0],[w,0],[w,h],[0,h]])
    q=np.float32(quad)
    # expand the quad slightly outward from its centre so content reaches under the bezel edge
    cen=q.mean(0); q=cen+(q-cen)*(1+grow/np.linalg.norm(q-cen,axis=1,keepdims=True))
    M=cv2.getPerspectiveTransform(src,q*ss)
    big=cv2.warpPerspective(rgb,M,(W*ss,H*ss),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0))
    cov=cv2.warpPerspective(np.ones((h,w),np.float32),M,(W*ss,H*ss),flags=cv2.INTER_LINEAR)
    warped=cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA)
    cov=cv2.resize(cov,(W,H),interpolation=cv2.INTER_AREA)
    # region of the old screen (exact bezel opening), feathered 1px
    reg=(cv2.imread(region_png,0) if region_png else screen_region(im,roi,mode)).astype(np.float32)/255
    reg=cv2.erode(reg,np.ones((3,3),np.uint8),iterations=1)
    reg=cv2.GaussianBlur(reg,(0,0),0.8)
    alpha=np.clip(reg*np.clip(cov*1.02,0,1),0,1)[...,None]
    # lighting: low-frequency luminance of the old screen, normalised
    old=im.astype(np.float32)
    lum=old.mean(2)
    m=(reg>0.5)&(lum>150)
    bright=np.where(m,lum,np.nan)
    # robust fill for drawings: replace dark pixels by local max via dilation before blur
    lum2=cv2.dilate(np.where(m,lum,0).astype(np.float32),np.ones((15,15),np.uint8))
    shade=cv2.GaussianBlur(lum2,(0,0),25)
    norm=cv2.GaussianBlur(m.astype(np.float32),(0,0),25)+1e-6
    shade=shade/norm
    ref=np.nanpercentile(bright,90)
    shade=np.clip(shade/ref,0.75,1.05)[...,None]
    # white balance of the old screen
    wb=np.array([np.percentile(old[...,i][m],90) for i in range(3)],np.float32)
    wb=wb/wb.max()
    wb=1-(1-wb)*tint_strength
    content=warped*shade*wb
    content=cv2.GaussianBlur(content,(0,0),blur)
    # faint glass reflection: diagonal gradient
    gx=np.linspace(0,1,W)[None,:]; gy=np.linspace(0,1,H)[:,None]
    refl=np.clip(1-np.abs((gx*0.6+gy*0.8)-0.55)*6,0,1)[...,None]*refl_amt
    content=content+refl
    out=old*(1-alpha)+np.clip(content,0,255)*alpha
    cv2.imwrite(out_path,np.clip(out,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95] if out_path.endswith('.jpg') else [])
    return out
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1]))
    composite(**cfg)
    print('ok')
