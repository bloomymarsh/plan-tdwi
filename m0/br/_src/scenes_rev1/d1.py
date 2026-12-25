import cv2,numpy as np
from PIL import Image, ImageDraw, ImageFilter
A="/home/claude/world/Character Illustrations/"
# --- video-call screen (portrait), 2x the phone's screen size
SW,SH=636,1310
room=Image.open('/home/claude/PLAN-TDWI/m0/th/lesson/img/st1.webp').convert('RGB').crop((1080,0,1440,620))
scr=room.resize((SW,round(SW*room.height/room.width))).crop((0,0,SW,SH)) if False else room.resize((SH*room.width//room.height,SH)).crop((0,0,SW,SH))
scr=scr.filter(ImageFilter.GaussianBlur(10))
te=Image.open('teacher_cut.png'); up=te.crop((0,0,te.width,int(te.height*0.42)))
s=1150/up.height; up=up.resize((round(up.width*s),1150),Image.LANCZOS)
scr.paste(up,(SW//2-up.width//2+40,SH-1150+60),up)
d=ImageDraw.Draw(scr)
# self view (Mopi, studio head render)
mv=Image.open('/home/claude/PLAN-TDWI/m0/th/lesson/img/head_mopi.webp').convert('RGBA')
tw=170; th=230; sv=Image.new('RGB',(tw,th),(225,236,248)); m=mv.copy(); m.thumbnail((tw,th)); sv.paste(m,((tw-m.width)//2,th-m.height),m)
mask=Image.new('L',(tw,th),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,tw,th),28,fill=255)
scr.paste(sv,(SW-tw-40,140),mask); d.rounded_rectangle((SW-tw-40,140,SW-40,140+th),28,outline=(255,255,255),width=5)
# call buttons
for i,(c,ic) in enumerate([((90,90,100),'mic'),((230,60,60),'end'),((90,90,100),'cam')]):
    cx=SW//2+(i-1)*170; cy=SH-150; d.ellipse((cx-56,cy-56,cx+56,cy+56),fill=c)
    if ic=='end': d.rounded_rectangle((cx-30,cy-9,cx+30,cy+11),10,fill='white')
    if ic=='mic': d.rounded_rectangle((cx-12,cy-30,cx+12,cy+10),12,fill='white'); d.arc((cx-24,cy-16,cx+24,cy+24),0,180,fill='white',width=6)
    if ic=='cam': d.rounded_rectangle((cx-32,cy-20,cx+14,cy+20),8,fill='white'); d.polygon([(cx+16,cy-6),(cx+34,cy-18),(cx+34,cy+18),(cx+16,cy+6)],fill='white')
scr.save('call_screen.png')
# --- put the screen into the phone (screen rect: centre 284.2,372.8; 317.8x655.0; -7.13 deg)
ph=Image.open('/home/claude/rev/new/ppt/media/image9.png').convert('RGBA')
phb=Image.open('/home/claude/PLAN-TDWI/m0/br/_src/scenes/phone_tilo.png')   # same phone with blank screen (sleeve recoloured)
# use the original (yellow) sleeve for Mopi: blank the original screen with the same mask
o=np.asarray(ph).copy()
g=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2GRAY)
dark=(g<60).astype(np.uint8)*255; dark=cv2.morphologyEx(dark,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
cnts,hier=cv2.findContours(dark,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
c=max([c for i_,c in enumerate(cnts) if hier[0][i_][3]!=-1],key=cv2.contourArea)
mk=np.zeros(g.shape,np.uint8); cv2.drawContours(mk,[c],-1,255,-1); mk=cv2.dilate(mk,np.ones((3,3),np.uint8))
yy,xx=np.mgrid[0:o.shape[0],0:o.shape[1]]
notch=(g<70)&(mk>0)&(yy<110)&(xx>180)&(xx<320)
scrmask=(mk>0)&~notch
b=o
big=scr.resize((318,655),Image.LANCZOS).convert('RGBA')
canvas=Image.new('RGBA',(589,761),(0,0,0,0))
rot=big.rotate(7.13,resample=Image.BICUBIC,expand=True)
canvas.paste(rot,(round(284.2-rot.width/2),round(372.8-rot.height/2)),rot)
cv=np.asarray(canvas)
sm=cv2.GaussianBlur(scrmask.astype(np.float32),(0,0),0.8)[...,None]
o[...,:3]=(o[...,:3]*(1-sm)+cv[...,:3]*sm).astype(np.uint8)
# keep the notch on top
Image.fromarray(o).save('phone_call.png')
