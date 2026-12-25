import numpy as np
from PIL import Image
from rembg import remove,new_session
S=new_session("isnet-general-use")
t=Image.open('trusted.png').convert('RGB')
c=t.crop((1220,180,1860,1450))
r=remove(c,session=S); r=r.crop(r.getbbox()); r.save('teacher_cut.png')
bg=Image.new('RGB',r.size,'#888'); bg.paste(r,(0,0),r); bg.thumbnail((400,600)); bg.save('teacher_prev.png')
