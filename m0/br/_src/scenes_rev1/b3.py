import cv2,numpy as np
from PIL import Image, ImageDraw, ImageFilter
A=Image.open('/tmp/sc/sceneA_full.png').convert('RGB')
# zoom: closer on Tilo under the blanket
x0,y0,w=606,375,920; h=round(w*9/16)
B=A.crop((x0,y0,x0+w,y0+h)).resize((1440,810),Image.LANCZOS)
s=1440/w
hx,hy=(1232-x0)*s,(650-y0)*s   # head centre in B
# thought cloud (upper left), small puffs trailing to Tilo's head
cl=Image.new('L',(1440,810),0); d=ImageDraw.Draw(cl)
cx,cy,rw,rh=430,235,320,185
import math
for i in range(14):
    t=2*math.pi*i/14; px=cx+rw*math.cos(t); py=cy+rh*math.sin(t); r=88+18*math.sin(i*1.7)
    d.ellipse((px-r,py-r,px+r,py+r),fill=255)
d.ellipse((cx-rw,cy-rh,cx+rw,cy+rh),fill=255)
for (px,py,r) in [(705,440,26),(748,470,18),(782,492,11)]:
    d.ellipse((px-r,py-r,px+r,py+r),fill=255)
cl=cl.filter(ImageFilter.GaussianBlur(1.2))
sh=cl.filter(ImageFilter.GaussianBlur(18))
B=Image.composite(Image.new('RGB',B.size,(60,70,120)),B,sh.point(lambda v:int(v*.35)).transform(B.size,Image.AFFINE,(1,0,-8,0,1,-14)))
B=Image.composite(Image.new('RGB',B.size,(255,255,255)),B,cl)
# inside: soft tinted panel, mum showing the phone to the teacher
inner=Image.new('L',B.size,0); ImageDraw.Draw(inner).ellipse((cx-rw+40,cy-rh+30,cx+rw-40,cy+rh-30),fill=255); inner=inner.filter(ImageFilter.GaussianBlur(30))
B=Image.composite(Image.new('RGB',B.size,(236,244,252)),B,inner.point(lambda v:int(v*.9)))
mum=Image.open('/tmp/sc/mum_cut.png'); te=Image.open('/tmp/sc/teacher_cut.png')
def put(img,cut,x,ybottom,height,crop_frac=1.0):
    c=cut.crop((0,0,cut.width,int(cut.height*crop_frac)))
    sc=height/c.height; c=c.resize((round(c.width*sc),round(height)),Image.LANCZOS)
    img.paste(c,(int(x),int(ybottom-c.height)),c); return c.width
# clip both figures to the inner cloud area
lay=Image.new('RGBA',B.size,(0,0,0,0))
put(lay,mum,cx-250,cy+rh-10,370,0.78)
put(lay,te,cx+40,cy+rh-10,370,0.52)
clipm=Image.new('L',B.size,0); ImageDraw.Draw(clipm).ellipse((cx-rw+10,cy-rh+5,cx+rw-10,cy+rh-12),fill=255); clipm=clipm.filter(ImageFilter.GaussianBlur(6))
la=np.asarray(lay).copy(); la[...,3]=(la[...,3].astype(np.float32)*np.asarray(clipm)/255).astype(np.uint8)
lay=Image.fromarray(la); B.paste(lay,(0,0),lay)
B.save('/tmp/sc/sceneB.png')
B.resize((960,540)).save('/tmp/sc/sceneB_s.png')
