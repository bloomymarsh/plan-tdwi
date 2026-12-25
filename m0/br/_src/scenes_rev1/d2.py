import cv2,numpy as np
from PIL import Image, ImageFilter, ImageDraw
mo=Image.open('/home/claude/rev/new/ppt/media/image94.png').convert('RGB'); mo=mo.crop((30,30,mo.width-30,mo.height-30))
W,H=1440,810
sc=0.75
right=mo.resize((round(810*mo.width/mo.height),810),Image.LANCZOS)
bg=Image.new('RGB',(W,H))
# left side: blurred, darkened extension of the same room
ext=mo.resize((W,round(W*mo.height/mo.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(28))
ext=Image.eval(ext,lambda v:int(v*.9)); bg.paste(ext,(0,0))
x0=1440-right.width; m=Image.new('L',right.size,255); md=np.asarray(m).copy().astype(np.float32)
f=120; md[:, :f]=np.linspace(0,255,f)[None,:]; bg.paste(right,(x0,0),Image.fromarray(md.astype(np.uint8)))
ph=Image.open('phone_call.png'); ph=ph.resize((round(707*sc),round(913*sc)),Image.LANCZOS)
sh=Image.new('L',(W,H),0); a=ph.split()[3]; sh.paste(a,(198+10,62+18)); sh=sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.45))
bg.paste(Image.new('RGB',(W,H),(20,20,40)),(0,0),sh)
bg.paste(ph,(198,62),ph)
bg.save('sceneD.png'); bg.resize((960,540)).save('sceneD_s.png')
