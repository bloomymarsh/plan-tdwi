import cv2,numpy as np
from PIL import Image, ImageFilter, ImageDraw
st3=Image.open('/home/claude/PLAN-TDWI/m0/br/_src/scenes/lesson_st3.png').convert('RGB')
fg=np.load('st3_fg.npy').astype(np.float32)/255
fa=Image.open('father_cut.png'); fa=fa.crop((0,0,fa.width,400))
s=1.75; fa=fa.resize((round(fa.width*s),round(fa.height*s)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
X,Y=175,55
lay=Image.new('RGBA',st3.size,(0,0,0,0)); lay.paste(fa,(X,Y),fa)
la=np.asarray(lay).astype(np.float32); al=la[...,3:]/255
# father sits behind the laptop and Mopi
al=al*(1-fg[...,None])
# fade his lower edge into the desk shadow
yy=np.mgrid[0:810,0:1440][0][...,None]; al*=np.clip((Y+fa.height-yy)/60,0,1)
base=np.asarray(st3).astype(np.float32)
# soft shadow of the father on the wall behind
shm=cv2.GaussianBlur(np.roll(np.roll(al[...,0],18,1),8,0),(0,0),20)
base*=(1-0.35*shm)[...,None]
out=base*(1-al)+la[...,:3]*al
Image.fromarray(out.clip(0,255).astype(np.uint8)).save('sceneE.png')
Image.fromarray(out.clip(0,255).astype(np.uint8)).resize((960,540)).save('sceneE_s.png')
