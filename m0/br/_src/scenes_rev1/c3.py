import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont
bg=Image.open('/tmp/sc/sceneC.png').convert('RGB')
W,H=bg.size
# locker panel (right): open locker door frame, phone resting on the shelf showing 15:00 over the family photo
px,py,pw,ph=1000,40,400,500
card=Image.new('RGBA',(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(card)
d.rounded_rectangle((0,0,pw,ph),36,fill=(150,160,175,255))
inner=(26,26,pw-26,ph-26)
g=np.zeros((ph-52,pw-52,3),np.float32); yy=np.linspace(0,1,ph-52)[:,None]
g[...]= (np.array([78,86,102])*(1-yy)+np.array([110,118,134])*yy)[:, :, None].transpose(0,2,1) if False else 0
for c,(a,b) in enumerate(zip([70,78,92],[104,112,128])): g[...,c]=a*(1-yy)+b*yy
card.paste(Image.fromarray(g.astype(np.uint8)),(26,26))
# vents at top of the door frame
for i in range(5): d.rounded_rectangle((pw/2-70,8+i*0+0,pw/2+70,18),5,fill=(120,130,145,255)) if i==0 else None
# shelf
d.rectangle((26,330,pw-26,350),fill=(170,178,190,255)); d.rectangle((26,350,pw-26,360),fill=(60,66,80,255))
# phone (landscape) leaning on the shelf
lock=Image.open('/home/claude/PLAN-TDWI/m0/br/_src/scenes/lock_family.webp').convert('RGB')
phw,phh=300,170
scr=lock.resize((phw-20,phh-20),Image.LANCZOS)
dim=Image.new('RGB',scr.size,(0,0,0)); scr=Image.blend(scr,dim,0.18)
sd=ImageDraw.Draw(scr); F=ImageFont.truetype('/tmp/sc/pjs800.ttf',34); f2=ImageFont.truetype('/tmp/sc/pjs700.ttf',15)
t='15:00'; tw=sd.textlength(t,font=F); sd.text((15,9),t,font=F,fill=(0,0,0)); sd.text((14,7),t,font=F,fill='white')
phone=Image.new('RGBA',(phw,phh),(0,0,0,0)); pd=ImageDraw.Draw(phone)
pd.rounded_rectangle((0,0,phw,phh),26,fill=(246,166,35,255)); pd.rounded_rectangle((6,6,phw-6,phh-6),22,fill=(20,20,24,255))
m=Image.new('L',scr.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,scr.width,scr.height),16,fill=255); phone.paste(scr,(10,10),m)
phone=phone.rotate(4,resample=Image.BICUBIC,expand=True)
sh=Image.new('L',card.size,0); ImageDraw.Draw(sh).ellipse((pw/2-150,318,pw/2+160,342),fill=150); sh=sh.filter(ImageFilter.GaussianBlur(8))
card.paste(Image.new('RGBA',card.size,(20,20,30,255)),(0,0),sh)
card.paste(phone,(int(pw/2-phone.width/2),334-phone.height),phone)
# lock icon on the frame
d.ellipse((pw-80,ph-80,pw-40,ph-40),fill=(200,206,215,255)); d.rounded_rectangle((pw-68,ph-66,pw-52,ph-50),3,fill=(90,98,112,255))
# drop shadow + paste
shadow=Image.new('L',(W,H),0); shadow.paste(card.split()[3],(px+10,py+16)); shadow=shadow.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.4))
bg.paste(Image.new('RGB',(W,H),(20,30,20)),(0,0),shadow)
bg.paste(card,(px,py),card)
bg.save('sceneC_locker.png'); bg.resize((960,540)).save('sceneC_s.png')
