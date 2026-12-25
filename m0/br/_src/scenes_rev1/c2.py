import cv2
import cv2,numpy as np
from PIL import Image, ImageDraw, ImageFilter
A="/home/claude/world/Character Illustrations/"
def ball(d):
    phi=(1+5**.5)/2
    V=np.array([[-1,phi,0],[1,phi,0],[-1,-phi,0],[1,-phi,0],[0,-1,phi],[0,1,phi],[0,-1,-phi],[0,1,-phi],[phi,0,-1],[phi,0,1],[-phi,0,-1],[-phi,0,1]],float)
    V/=np.linalg.norm(V,axis=1,keepdims=True)
    R=cv2.Rodrigues(np.array([0.5,0.3,0.2]))[0]; V=V@R.T
    y,x=np.mgrid[0:d,0:d]; u=(x-d/2+.5)/(d/2); v=(y-d/2+.5)/(d/2); r2=u*u+v*v; inside=r2<=1
    z=np.sqrt(np.clip(1-r2,0,1)); N=np.dstack([u,-v,z])
    dots=N@V.T; black=dots.max(2)>0.93
    L=np.array([-.4,.6,.7]); L/=np.linalg.norm(L)
    sh=np.clip(N@L,0,1)*0.75+0.3
    col=np.where(black[...,None],np.array([35,35,40]),np.array([248,248,245]))*sh[...,None]
    spec=np.clip(N@L,0,1)**30*90; col=col+spec[...,None]
    a=(np.clip((1-np.sqrt(r2))*d/2,0,1)*255)*inside
    return Image.fromarray(np.dstack([np.clip(col,0,255),a]).astype(np.uint8))
im0=cv2.imread('pitch_clean2.png')
# remove the far kid's ball (two balls read as a mistake) and soften the tree seam
x,y=1560,1035
mm=np.zeros(im0.shape[:2],np.uint8); cv2.circle(mm,(x,y),40,255,-1)
src=im0[y-80:y+80,x-360:x-200].copy(); m_=np.full(src.shape[:2],255,np.uint8); m_[:3]=0;m_[-3:]=0;m_[:,:3]=0;m_[:,-3:]=0
im0=cv2.seamlessClone(src,im0,m_,(x+6,y),cv2.NORMAL_CLONE)
bl=cv2.GaussianBlur(im0,(0,0),22).astype(np.float32)
am=np.zeros(im0.shape[:2],np.float32); am[380:900,880:1040]=1; am=cv2.GaussianBlur(am,(0,0),40)[...,None]
im0=(im0*(1-am)+bl*am).astype(np.uint8)
fp=Image.fromarray(im0[:,:,::-1]).resize((1500,983),Image.LANCZOS)
bg=fp.crop((20,120,1460,930))
mo=Image.open('climb_cut.png')
ma=np.asarray(mo).copy()
b=(ma[...,3]>100).astype(np.uint8)*255
ff=b.copy(); hh,ww=b.shape; fm=np.zeros((hh+2,ww+2),np.uint8); cv2.floodFill(ff,fm,(0,0),255)
holes=cv2.bitwise_not(ff)
n_,lab_,st_,_=cv2.connectedComponentsWithStats((holes>0).astype(np.uint8))
keep_=np.zeros_like(holes)
for i_ in range(1,n_):
    if st_[i_,4]<1500 and st_[i_,1]<hh*0.3: keep_[lab_==i_]=255
holes=keep_; ma[...,3]=np.maximum(ma[...,3],holes)
# hole pixels take nearby hair colour
hm=(holes>0).astype(np.uint8)
ma[...,:3]=cv2.inpaint(ma[...,:3],hm,5,cv2.INPAINT_TELEA)
a=cv2.erode(ma[...,3],np.ones((5,5),np.uint8)); a=cv2.GaussianBlur(a,(0,0),1.2); ma[...,3]=a
mo=Image.fromarray(ma)
H=600; s=H/mo.height; mo=mo.resize((round(mo.width*s),H),Image.LANCZOS)
mx,my=300,772-H
sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((mx+20,760,mx+mo.width-10,792),fill=120); sh=sh.filter(ImageFilter.GaussianBlur(14))
bg.paste(Image.new('RGB',bg.size,(40,60,30)),(0,0),sh)
bg.paste(mo,(mx,my),mo)
b=ball(92); bx,by=mx+mo.width-30,690
sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((bx+6,by+84,bx+100,by+104),fill=130); sh=sh.filter(ImageFilter.GaussianBlur(8))
bg.paste(Image.new('RGB',bg.size,(40,60,30)),(0,0),sh); bg.paste(b,(bx,by),b)
bg.save('sceneC.png'); bg.resize((960,540)).save('sceneC_s.png')
