import numpy as np, cv2
from PIL import Image
exec(open('/home/claude/cut_sleep.py').read().split("def cut")[0])
REF={'happy':'gecko_normal_happy','sleeping':'gecko_normal_sleeping','baby':'gecko_baby_normal'}
def bbox(al,t=.25):
    ys,xs=np.where(al>t); return xs.min(),ys.min(),xs.max(),ys.max()
def go(src,key):
    a=np.array(Image.open(src).convert('RGB')); H,W=a.shape[:2]; cw=W//3
    for i,(pose,ref) in enumerate(REF.items()):
        cell=a[:, i*cw+12:(i+1)*cw-12]
        out,al=matte(cell)
        x0,y0,x1,y1=bbox(al); crop=out[y0:y1+1,x0:x1+1]
        R=Image.open(D+ref+'.webp'); RW,RH=R.size; rx0,ry0,rx1,ry1=bbox(np.array(R)[:,:,3]/255.)
        s=(rx1-rx0)/(x1-x0); nw,nh=int((x1-x0+1)*s),int((y1-y0+1)*s)
        im=Image.fromarray(crop,'RGBA').resize((nw,nh),Image.LANCZOS)
        C=Image.new('RGBA',(RW,RH),(0,0,0,0)); px=rx0; py=ry1-nh+1
        if py<0: py=0
        C.alpha_composite(im,(px,py))
        name={'happy':'gecko_'+key,'sleeping':'gecko_'+key+'_sleeping','baby':'gecko_baby_'+key}[pose]
        C.save('/home/claude/fan_out/'+name+'.webp',quality=90,method=6); print(name,(nw,nh),'ref',(rx1-rx0,ry1-ry0))
U='/mnt/user-data/uploads/'
for f,k in [('cb583006','star'),('d36c9235','rainbow'),('b31a159a','cloud'),('ace979d8','heart')]: go(U+f+'-image.png',k)
import glob
fs=sorted(glob.glob('/home/claude/fan_out/*.webp'));S=Image.new('RGBA',(3*360,4*250),(90,70,55,255))
for j,k in enumerate(['star','rainbow','cloud','heart']):
    for i,n in enumerate(['gecko_'+k,'gecko_'+k+'_sleeping','gecko_baby_'+k]):
        S.alpha_composite(Image.open('/home/claude/fan_out/'+n+'.webp').resize((352,240)),(i*360,j*250))
S.convert('RGB').save('/home/claude/fan_prev.png')
