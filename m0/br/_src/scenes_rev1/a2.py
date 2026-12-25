import cv2,numpy as np
k=1.786; K=lambda v:int(round(v*k))
im=cv2.imread('/tmp/sc/bed_clean.png'); H,W=im.shape[:2]
def sc(x0,x1,y0,y1,dx):
    global im
    src=im[K(y0):K(y1),K(x0)-K(dx):K(x1)-K(dx)].copy()
    m=np.full(src.shape[:2],255,np.uint8); m[:3,:]=0;m[-3:,:]=0;m[:,:3]=0;m[:,-3:]=0
    c=(K(x0)+src.shape[1]//2, K(y0)+src.shape[0]//2)
    im=cv2.seamlessClone(src,im,m,c,cv2.NORMAL_CLONE)
sc(575,770,140,280,-190)
sc(590,765,268,352,-150)
sc(600,770,345,470,-150)
imf=im.astype(np.float32)
dst=imf[K(271):K(346),K(582):K(762)]; src=imf[K(271):K(346),K(742):K(742)+dst.shape[1]].copy()
f=K(12); a=np.ones(dst.shape[1],np.float32); a[:f]=np.linspace(0,1,f); a[-f:]=np.linspace(1,0,f)
imf[K(271):K(346),K(582):K(762)]=dst*(1-a[None,:,None])+src*a[None,:,None]
wd=imf[K(150):K(268),K(582):K(762)]; wsrc=imf[K(150):K(268),K(772):K(772)+wd.shape[1]].copy()
imf[K(150):K(268),K(582):K(762)]=wd*(1-a[None,:,None])+wsrc*a[None,:,None]

def gainfix(y0,y1,x0,x1):
    r=imf[y0:y1,x0:x1]; L=imf[y0:y1,x0-6:x0-2].mean(1); R=imf[y0:y1,x1+2:x1+6].mean(1)
    gl=L/np.maximum(r[:,2:6].mean(1),1); gr=R/np.maximum(r[:,-6:-2].mean(1),1)
    t=np.linspace(0,1,x1-x0)[None,:,None]
    g=gl[:,None,:]*(1-t)+gr[:,None,:]*t
    g=cv2.GaussianBlur(g.astype(np.float32),(0,0),3)
    imf[y0:y1,x0:x1]=r*g

def interp_fill(y0,y1,x0,x1,gx0,gx1):
    L=imf[y0:y1,x0-10:x0-2].mean(1); R=imf[y0:y1,x1+2:x1+10].mean(1)
    t=np.linspace(0,1,x1-x0)[None,:,None]
    base=L[:,None,:]*(1-t)+R[:,None,:]*t
    g=imf[y0:y1,gx0:gx1]; g=g-cv2.GaussianBlur(g,(0,0),5)
    gg=np.tile(g,(1,(x1-x0)//g.shape[1]+1,1))[:, :x1-x0]
    imf[y0:y1,x0:x1]=base+gg
interp_fill(K(273),K(347),K(583),K(765),K(510),K(578))
interp_fill(K(140),K(270),K(578),K(772),K(800),K(880))

# pillow tint fix: take chroma from the clean left pillow
r=imf[K(350):K(440),K(600):K(770)]; ref=imf[K(360):K(420),K(500):K(590)].reshape(-1,3).mean(0)
lum=r.mean(2,keepdims=True); r[:]=ref[None,None,:]*(lum/ref.mean())
imf[K(350):K(440),K(600):K(770)]=r
# fleece: flat colour + high-frequency grain from a clean patch (randomly offset tiles, blended)
p=imf[K(560):K(640),K(60):K(260)].copy()
grain=p-cv2.GaussianBlur(p,(0,0),6)
base=np.median(p.reshape(-1,3),0)
rng=np.random.default_rng(3)
G=np.zeros((H,W,3),np.float32); th,tw=grain.shape[:2]
for y in range(-th,H,th//2):
    for x in range(-tw,W,tw//2):
        oy,ox=rng.integers(0,th//3),rng.integers(0,tw//3)
        t=grain[oy:,ox:]; w=np.outer(np.hanning(t.shape[0]),np.hanning(t.shape[1]))[...,None]
        ys,xs=max(y,0),max(x,0); ye,xe=min(y+t.shape[0],H),min(x+t.shape[1],W)
        if ye<=ys or xe<=xs: continue
        G[ys:ye,xs:xe]+=(t*w)[ys-y:ye-y,xs-x:xe-x]
tex=base[None,None,:]*1.02+G*0.55
# Tilo's head on the pillow (studio cut-out "Worried-anxious"), peeking out
from PIL import Image
hd=Image.open('/tmp/sc/head_raw.png'); sH=0.43
hd=hd.resize((round(hd.width*sH),round(hd.height*sH)),Image.LANCZOS)
hx,hy=1232-round(420*sH),714-round(555*sH)
ha=np.asarray(hd).astype(np.float32); al=ha[...,3:]/255
# contact shadow on pillow
shm=np.zeros((H,W),np.float32); cv2.ellipse(shm,(1232,700),(170,120),0,0,360,1,-1); shm=cv2.GaussianBlur(shm,(0,0),30)
imf*= (1-0.22*shm)[...,None]
reg=imf[hy:hy+hd.height,hx:hx+hd.width]; reg[:]=reg*(1-al)+ha[...,2::-1]*al
P=np.array([(30,630),(80,580),(160,548),(250,520),(320,502),(380,452),(430,392),(500,388),(560,400),(610,392),(660,405),(720,428),(790,445),(860,474),(905,530),(918,600),(905,660),(30,660)],np.float32)*k
mask=np.zeros((H,W),np.uint8); cv2.fillPoly(mask,[P.astype(np.int32)],255)
cv2.ellipse(mask,(1232,806),(250,82),0,0,360,255,-1)
mask=(cv2.GaussianBlur(mask,(0,0),18)>127).astype(np.uint8)*255
yy,xx=np.mgrid[0:H,0:W]
h=cv2.GaussianBlur(mask.astype(np.float32)/255,(0,0),50)
body=np.exp(-(((xx-K(470))/K(170))**2+((yy-K(450))/K(80))**2))+0.8*np.exp(-(((xx-K(630))/K(90))**2+((yy-K(440))/K(70))**2))+0.6*np.exp(-(((xx-K(250))/K(90))**2+((yy-K(540))/K(60))**2))
h=h*(0.5+0.9*body)
cr=np.zeros((H,W),np.float32)
for a_,b_,c_ in [((330,600),(400,500),(470,420)),((520,620),(560,520),(600,430)),((180,600),(230,540),(280,480)),((700,600),(720,520),(760,470))]:
    pp=np.array([a_,b_,c_],np.float32)*k; t=np.linspace(0,1,80)[:,None]
    q=((1-t)**2*pp[0]+2*(1-t)*t*pp[1]+t**2*pp[2]).astype(np.int32)
    cv2.polylines(cr,[q],False,1.0,K(5))
cr=cv2.GaussianBlur(cr,(0,0),K(6))
h=h-0.06*cr
gy,gx=np.gradient(h*140)
n=np.dstack([-gx,-gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-0.5,-0.5,0.7]); L/=np.linalg.norm(L)
shade=0.5+0.7*np.clip((n*L).sum(2),0,1)
shade*=1-0.12*np.clip((yy-K(560))/K(100),0,1)
lay=tex*shade[...,None]
sh=cv2.GaussianBlur(mask.astype(np.float32)/255,(0,0),22)
lip=np.zeros((H,W),np.float32); cv2.ellipse(lip,(1232,712),(200,20),0,0,360,1,-1); lip=cv2.GaussianBlur(lip,(0,0),10)*(1-mask/255)
imf*=(1-0.3*lip)[...,None]
imf*=(1-0.35*np.clip(sh-mask/255,0,1))[...,None]
a=cv2.GaussianBlur(mask.astype(np.float32)/255,(0,0),1.5)[...,None]
imf=imf*(1-a)+lay*a
o=np.clip(imf,0,255).astype(np.uint8)
cv2.imwrite('/tmp/sc/bed_mound.png',o); np.save('/tmp/sc/mound_mask.npy',mask)
cv2.imwrite('/tmp/sc/bm_s.png',cv2.resize(o,(1000,658)))
