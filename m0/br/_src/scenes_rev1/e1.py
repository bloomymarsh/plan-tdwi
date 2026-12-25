import cv2,numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageDraw
from rembg import remove,new_session
S=new_session("isnet-general-use")
st4=Image.open('/home/claude/PLAN-TDWI/m0/br/_src/scenes/lesson_st4.png').convert('RGB')
fc=st4.crop((800,0,1120,560))
f=np.asarray(remove(fc,session=S)).copy()
a=(f[...,3]>60).astype(np.uint8); n,lab,stt,_=cv2.connectedComponentsWithStats(a); k=1+np.argmax(stt[1:,4]); f[...,3]=np.where(lab==k,f[...,3],0)
fa=Image.fromarray(f); fa=fa.crop(fa.getbbox()); fa=ImageOps.mirror(fa); fa.save('father_cut.png')
st3=Image.open('/home/claude/PLAN-TDWI/m0/br/_src/scenes/lesson_st3.png').convert('RGB')
fg=np.asarray(remove(st3,session=S,only_mask=True)); np.save('st3_fg.npy',fg)
Image.fromarray(fg).resize((720,405)).save('st3_fg.png')
bg=Image.new('RGB',fa.size,'#888'); bg.paste(fa,(0,0),fa); bg.save('fa_prev.png'); print(fa.size)
