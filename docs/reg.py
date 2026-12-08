import numpy as np, cv2, json, glob, os
from PIL import Image
G='/home/claude/work/g0'
P={'pata3':(182,473),'pata4':(498,478),'torso':(136,275),'pata1':(96,505),'pata2':(356,485),'ant1':(378,94),'cabeza':(406,242),'ojo':(485,322),'boca':(420,409),'cuerno':(561,136),'cola':(35,285),'ant2':(422,77)}
def guide(n):
  if n=='cola': return Image.open(f'{G}/cola_manu.png')
  if n=='ant2': return Image.open(f'{G}/ant2.png').rotate(-15,expand=True,resample=Image.BICUBIC)
  return Image.open(f'{G}/{n}.png')
def mask(im): return (np.array(im)[...,3]>60).astype(np.float32)
def reg(rim,gim,flips=(0,),scales=np.arange(.9,1.11,.02)):
  g=mask(gim); pad=160; gp=np.pad(g,pad); best=None
  for fl in flips:
    im=rim.transpose(Image.FLIP_LEFT_RIGHT) if fl else rim
    for s in scales:
      r_=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS); r=mask(r_)
      if r.shape[0]>=gp.shape[0] or r.shape[1]>=gp.shape[1]: continue
      ov=cv2.matchTemplate(gp,r,cv2.TM_CCORR); iou=ov/(g.sum()+r.sum()-ov)
      _,mv,_,ml=cv2.minMaxLoc(iou)
      if best is None or mv>best[0]: best=(mv,fl,s,(ml[0]-pad,ml[1]-pad),r_)
  return best
out={}
for d in sorted(glob.glob('*_[12]')):
  res={}
  for n in P:
    f=f'{d}/{n}.png'
    if not os.path.exists(f): continue
    rim=Image.open(f)
    if n=='ant2': rim=rim.rotate(-15,expand=True,resample=Image.BICUBIC)
    b=reg(rim,guide(n),flips=(0,1) if n=='cola' else (0,))
    iou,fl,s,(dx,dy),r_=b
    os.makedirs(f'{d}/m',exist_ok=True); r_.save(f'{d}/m/{n}.png')
    res[n]=[P[n][0]+dx,P[n][1]+dy,r_.width,r_.height,round(float(iou),2),fl,round(float(s),2)]
  out[d]=res; print(d,{k:(v[4],v[5]) for k,v in res.items()})
json.dump(out,open('reg.json','w'))
