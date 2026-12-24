import cv2, numpy as np, sys
def snow_letters(img, box, scale=1.0, seed=1, excl=()):
    x0,y0,x1,y1 = box
    roi = img[y0:y1, x0:x1].astype(np.int16)
    b,g,r = roi[...,0], roi[...,1], roi[...,2]
    white = (r>215)&(g>215)&(b>215)
    pink = (r>200)&(g<95)&(b>80)
    yellow = (r>220)&(g>180)&(b<90)
    dark = ((r<70)&(g<70)&(b<70)).astype(np.uint8)
    m0 = (white|pink).astype(np.uint8)
    m0 = cv2.morphologyEx(m0, cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m0, 8)
    darkd = cv2.dilate(dark, np.ones((7,7),np.uint8))
    mask = np.zeros_like(m0)
    for i in range(1, n):
        if stats[i,4] < 900*scale*scale: continue
        comp = (lab==i).astype(np.uint8); ring = cv2.dilate(comp, np.ones((3,3),np.uint8)) - comp
        if ring.sum() and (ring & darkd).sum() / ring.sum() > 0.7: mask |= comp
    for ex in excl: mask[ex[1]-y0:ex[3]-y0, ex[0]-x0:ex[2]-x0] = 0
    sh = int(5*scale)
    abv = np.zeros_like(dark); abv[sh:] = dark[:-sh]
    above = np.zeros_like(mask); above[sh:] = mask[:-sh]
    edge = (mask==1) & (above==0) & (abv==1)
    # spessore variabile lungo x
    H,W = mask.shape
    rng = np.random.default_rng(seed)
    xs = np.arange(W); th = (8 + 3*np.sin(xs*0.07+seed) + 2.5*np.sin(xs*0.023+seed*2))*scale
    snow = np.zeros((H,W),np.uint8)
    ys, xs_ = np.nonzero(edge)
    for y,x in zip(ys,xs_):
        t = int(th[x]); snow[max(0,y-t):y+int(2*scale), x] = 255
    snow = cv2.GaussianBlur(snow,(0,0),2.2*scale); snow = (snow>110).astype(np.uint8)*255
    # ghiaccioli
    for y,x in zip(ys[::1],xs_[::1]):
        if rng.random()<0.0025:
            L = int(rng.integers(6,16)*scale); w=int(2.5*scale)+1
            pts=np.array([[x-w,y],[x+w,y],[x,y+L]],np.int32); cv2.fillPoly(snow,[pts],255)
    outline = cv2.dilate(snow, np.ones((int(3*scale)+1,int(3*scale)+1),np.uint8)) - snow
    out = img.copy(); reg = out[y0:y1,x0:x1]
    reg[outline>0] = (40,30,30)
    # neve con ombra azzurrina in basso
    ys2 = np.arange(H)[:,None].repeat(W,1)
    shade = cv2.GaussianBlur(snow,(0,0),3*scale)
    col = np.zeros((H,W,3),np.uint8); col[:] = (255,252,248)
    blue = np.zeros((H,W,3),np.uint8); blue[:] = (240,215,190)
    dist = cv2.distanceTransform(snow,cv2.DIST_L2,3); edge_bot = (dist<3*scale)
    m = snow>0
    reg[m] = col[m]
    lower = m & np.roll(~m,int(-3*scale),axis=0)
    reg[lower] = blue[lower]
    return out
def lights(img, y, x0, x1, step, sag, r, seed=0):
    cols=[(59,59,255),(63,210,255),(122,240,60),(255,182,79),(217,122,255)]
    out=img.copy(); seg=step*4
    pts=[(x, int(y+np.sin(((x-x0)%seg)/seg*np.pi)*sag)) for x in range(x0,x1,3)]
    cv2.polylines(out,[np.array(pts,np.int32)],False,(30,40,30),max(2,r//3),cv2.LINE_AA)
    k=0
    for x in range(x0+step//2,x1,step):
        yy=int(y+np.sin(((x-x0)%seg)/seg*np.pi)*sag)+r
        c=cols[k%5]; k+=1
        glow=out.copy(); cv2.circle(glow,(x,yy),r*3,c,-1,cv2.LINE_AA); out=cv2.addWeighted(glow,0.25,out,0.75,0)
        cv2.ellipse(out,(x,yy),(r,int(r*1.35)),0,0,360,c,-1,cv2.LINE_AA)
        cv2.circle(out,(x-r//3,yy-r//2),max(1,r//3),(255,255,255),-1,cv2.LINE_AA)
        cv2.rectangle(out,(x-r//2,yy-int(r*1.6)),(x+r//2,yy-int(r*1.1)),(40,40,40),-1)
    return out
def frost_and_flakes(img, n, seed=3):
    H,W=img.shape[:2]; rng=np.random.default_rng(seed)
    out=img.copy()
    # tono più freddo
    out=cv2.addWeighted(out,0.9,np.full_like(out,(255,225,200)),0.1,0)
    # brina negli angoli
    yy,xx=np.mgrid[0:H,0:W]
    for cx,cy in [(0,0),(W,0),(0,H),(W,H)]:
        d=np.sqrt((xx-cx)**2+(yy-cy)**2)/(0.35*min(W,H)); a=np.clip(1-d,0,1)**2*0.55
        out=(out*(1-a[...,None])+255*a[...,None]).astype(np.uint8)
    lay=np.zeros((H,W),np.uint8)
    for _ in range(n):
        x,y=int(rng.integers(0,W)),int(rng.integers(0,H)); r=float(rng.uniform(1.5,5.5))*W/1672
        cv2.circle(lay,(x,y),max(1,int(r)),int(rng.integers(150,255)),-1,cv2.LINE_AA)
    lay=cv2.GaussianBlur(lay,(0,0),0.8); a=(lay/255.0)[...,None]
    out=(out*(1-a)+255*a).astype(np.uint8)
    return out
