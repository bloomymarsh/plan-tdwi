import cv2,numpy as np
from PIL import Image, ImageFilter, ImageDraw
from rembg import remove,new_session
S=new_session("isnet-general-use")
A="/home/claude/world/Character Illustrations/"
m=Image.open(A+"Module1/Full Length Characters & Scenes/Mopi Climb.png").convert('RGB'); print(m.size)
r=np.asarray(remove(m,session=S)).copy()
hsv=cv2.cvtColor(r[...,:3],cv2.COLOR_RGB2HSV); H,Sa=hsv[...,0],hsv[...,1]
blk=((H>=95)&(H<=125)&(Sa>110))|((H>=40)&(H<=85)&(Sa>90))|((H<=12)|(H>=170))&(Sa>140)
r[...,3][blk]=0
Image.fromarray(r).save('climb_raw.png')
bg=Image.new('RGB',m.size,'#888'); o=Image.fromarray(r); bg.paste(o,(0,0),o); bg.thumbnail((600,600)); bg.save('climb_prev.png')
