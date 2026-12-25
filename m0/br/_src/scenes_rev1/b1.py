import cv2,numpy as np
from PIL import Image
from rembg import remove,new_session
S=new_session("isnet-general-use")
A="/home/claude/world/Character Illustrations/"
st1=Image.open('/home/claude/PLAN-TDWI/m0/id/lesson/img/st1.webp').convert('RGB')
c=st1.crop((120,160,470,810))
m=np.asarray(remove(c,session=S,only_mask=True)).astype(np.float32)
a=np.asarray(c).astype(np.float32)
hsv=cv2.cvtColor(np.asarray(c),cv2.COLOR_RGB2HSV)
yellow=(hsv[...,0]>=15)&(hsv[...,0]<=35)&(hsv[...,1]>120)
m[yellow]=0
# remove Mopi's head region (right of mum's face, above her hands)
poly=np.array([[240,110],[350,110],[350,320],[262,300]])   # crop coords
cv2.fillPoly(m,[poly],0)
m=cv2.GaussianBlur(m,(0,0),1.0)
rgba=np.dstack([a,m]).astype(np.uint8); im=Image.fromarray(rgba); im=im.crop(im.getbbox()); im.save('mum_cut.png')
t=Image.open(A+"Module5/Full Length Characters and Scenarios/Mopi & Tilo Consult A Trusted Adult.png").convert('RGB')
print(t.size)
t.save('trusted.png')
bg=Image.new('RGB',im.size,'#888'); bg.paste(im,(0,0),im); bg.save('mum_prev.png')
