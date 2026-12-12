import sys, numpy as np, cv2
from PIL import Image
D='/home/claude/gecko-house/img/'
def matte(cell):
    near=(cell.min(axis=2)>=225).astype(np.uint8)
    n,l=cv2.connectedComponents(near)
    border=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0}
    bg=np.isin(l,list(border)); fg=~bg
    ring=cv2.dilate(bg.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)&fg
    alpha=np.where(fg,1.0,0.0); mn=cell.min(axis=2).astype(np.float32)
    alpha[ring]=np.clip((255-mn)/150.0,0,1)[ring]
    rgb=cell.astype(np.float32); al=alpha[...,None]
    un=np.clip((rgb-255*(1-al))/np.maximum(al,1e-3),0,255)
    rgb=np.where(ring[...,None],un,rgb)
    return np.dstack([rgb,alpha*255]).astype(np.uint8),alpha
def cut(src,names,row=1,suffix='_sleeping',ref='gecko_normal_sleeping'):
    a=np.array(Image.open(src).convert('RGB')); k=a.shape[1]/2048
    cw,ch=512,576; RW,RH=Image.open(D+ref+'.webp').size
    s=(cw-40)/RW; w,h=int(RW*s),int(RH*s)
    for i,nm in enumerate(names):
        x=i*cw+(cw-w)//2; y=row*ch+(ch-h)//2
        x0,y0,x1,y1=[int(round(v*k)) for v in (x,y,x+w,y+h)]
        cell=cv2.resize(a[y0:y1,x0:x1],(RW,RH),interpolation=cv2.INTER_CUBIC)
        out,al=matte(cell)
        Image.fromarray(out,'RGBA').save('/home/claude/sleep_out/'+nm+suffix+'.webp',quality=88,method=6)
        ys,xs=np.where(al>.25); print(nm, xs.min(),ys.min(),xs.max(),ys.max(), 'edge' if xs.min()<2 or ys.min()<2 or xs.max()>RW-3 or ys.max()>RH-3 else '')
U='/mnt/user-data/uploads/'
G=[['hypo','superhypo','supertang','blizzard'],['pattern','eclipse','supersnow','snowalb'],['tangelo','patalb','snowecl','blazing'],['raptor','ssalb','totalecl','diablo']]
for f,g in zip(['f5dc4c0b','84d518f5','ee8ce540','3e847081'],G): cut(U+f+'-image.png',['gecko_'+m for m in g])
