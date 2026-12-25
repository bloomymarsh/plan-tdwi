import cv2,numpy as np
from PIL import Image
from rembg import remove,new_session
S=new_session("isnet-general-use")
A="/home/claude/world/Character Illustrations/"
im=Image.open(A+"Module4/Full Length Characters and Scenarios/Scenario_1_2.png").convert("RGB")
m=np.asarray(remove(im,session=S,only_mask=True))
np.save('/tmp/sc/tilo_mask.npy',m)
mm=cv2.dilate((m>40).astype(np.uint8)*255,np.ones((31,31),np.uint8))
out=cv2.inpaint(np.asarray(im)[:,:,::-1].copy(),mm,15,cv2.INPAINT_TELEA)
cv2.imwrite('/tmp/sc/bed_clean.png',out)
ys,xs=np.where(m>40); print(xs.min(),xs.max(),ys.min(),ys.max())
