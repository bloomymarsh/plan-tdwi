import cv2,numpy as np
from PIL import Image
k=1.786; K=lambda v:int(round(v*k))
im=cv2.imread('/tmp/sc/bed_mound.png').astype(np.float32); H,W=im.shape[:2]
# feather the headboard seam
for x in []:
    band=im[K(268):K(352),x-14:x+14]; im[K(268):K(352),x-14:x+14]=cv2.GaussianBlur(band,(0,0),5)
# phone lying face down on the bedside table, its screen light leaking out
cx,cy=K(312),K(447)
glow=np.zeros((H,W),np.float32); cv2.ellipse(glow,(cx,cy+4),(K(34),K(9)),0,0,360,1,-1); glow=cv2.GaussianBlur(glow,(0,0),K(7))
im+= (glow/glow.max())[...,None]*np.array([255,235,200],np.float32)*0.45   # BGR: cool white-blue
pts=np.array([[cx-K(22),cy-K(6)],[cx+K(18),cy-K(8)],[cx+K(26),cy+K(3)],[cx-K(16),cy+K(5)]],np.int32)
sh=np.zeros((H,W),np.float32); cv2.fillPoly(sh,[pts+[0,K(3)]],1); sh=cv2.GaussianBlur(sh,(0,0),3)
im*=(1-0.35*sh)[...,None]
body=np.zeros((H,W),np.uint8); cv2.fillPoly(body,[pts],255); body=cv2.GaussianBlur(body,(0,0),1.2)
case=np.array([40,190,246],np.float32)   # yellow case (BGR), as in the photo scene
b=body.astype(np.float32)/255
yy=np.mgrid[0:H,0:W][0]; tone=1.08-0.25*np.clip((yy-(cy-K(5)))/K(10),0,1)
im=im*(1-b[...,None])+(case*tone[...,None])*b[...,None]
# camera bump hint
cv2.circle(im,(cx-K(10),cy-K(3)),K(1.6),(70,120,150),-1,cv2.LINE_AA)
im=np.clip(im,0,255).astype(np.uint8)
cv2.imwrite('/tmp/sc/sceneA_full.png',im)
cv2.imwrite('/tmp/sc/tbl.png',im[K(380):K(520),K(240):K(480)])
