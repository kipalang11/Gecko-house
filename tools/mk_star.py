import numpy as np, cv2, math
from PIL import Image
D='/home/claude/gecko-house/img/'
def starpoly(cx,cy,R):
    pts=[]
    for i in range(10):
        r=R if i%2==0 else R*0.45; t=-math.pi/2+i*math.pi/5
        pts.append([cx+r*math.cos(t),cy+r*math.sin(t)])
    return np.array(pts,np.int32)
def star(src,dst,seed=1):
    im=np.array(Image.open(D+src+'.webp').convert('RGBA')); rgb=im[...,:3].copy(); a=im[...,3]
    hsv=cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV).astype(np.int32); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    out=rgb.astype(np.float32)
    body=(h>=14)&(h<=35)&(s>80)&(v>165)&(a>0)
    spot=(h>=3)&(h<=32)&(s>60)&(v>=95)&(v<=168)&(a>0)
    cream=(s<=80)&(v>195)&(a>0)
    navy=np.array([66,60,160],np.float32); lav=np.array([160,150,225],np.float32); gold=np.array([255,216,72],np.float32)
    t=(v/255.0)[...,None]
    out[body]=(navy*(0.6+0.5*t))[body].clip(0,255)
    out[cream]=(lav*(0.78+0.25*t))[cream].clip(0,255)
    n,l,st,cen=cv2.connectedComponentsWithStats(spot.astype(np.uint8),8)
    stars=[];eye=np.zeros(a.shape,np.uint8)
    for i in range(1,n):
        x,y,w,hh,ar=st[i]
        if ar>900 and max(w,hh)/max(1,min(w,hh))<1.6 and ar/(w*hh)>0.55: eye[l==i]=1
    eye=cv2.dilate(eye,np.ones((25,25),np.uint8)).astype(bool)
    left=(h>=3)&(h<=35)&(s>60)&(v>=95)&(a>0)&~body&~eye&~spot
    out[left]=navy*0.8
    for i in range(1,n):
        x,y,w,hh,ar=st[i]
        if ar<70 or eye[int(cen[i][1]),int(cen[i][0])]:
            if not eye[int(cen[i][1]),int(cen[i][0])]: out[l==i]=navy*0.8
            continue
        fill=ar/(w*hh); asp=max(w,hh)/max(1,min(w,hh))
        if ar>900 and asp<1.6 and fill>0.55: continue   # eye -> keep
        out[l==i]=navy*0.78
        if ar<=900: stars.append((cen[i][0],cen[i][1],max(8,math.sqrt(ar)*0.9)))
        else:  # band: sprinkle 2-3 stars along it
            ys,xs=np.where(l==i); rng=np.random.default_rng(i)
            for _ in range(max(1,int(ar/700))):
                j=rng.integers(len(xs)); stars.append((xs[j],ys[j],10))
    o=np.dstack([out.clip(0,255).astype(np.uint8),a]).copy()
    for cx,cy,R in stars:
        p=starpoly(cx,cy,R)
        cv2.fillPoly(o,[p],(255,216,72,255),lineType=cv2.LINE_AA)
    o[...,3]=a
    Image.fromarray(o,'RGBA').save(D+dst+'.webp',quality=90,method=6)
star('gecko_normal_happy','gecko_star'); star('gecko_normal_sleeping','gecko_star_sleeping'); star('gecko_baby_normal','gecko_baby_star')
S=Image.new('RGBA',(3*720,500),(255,255,255,255))
for i,f in enumerate(['gecko_star','gecko_star_sleeping','gecko_baby_star']):
    S.alpha_composite(Image.open(D+f+'.webp'),(i*720+7,10))
S.convert('RGB').save('/home/claude/star_prev.png')
