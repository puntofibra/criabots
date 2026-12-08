import sys,numpy as np,glob,os
from PIL import Image
from scipy import ndimage
from scipy.optimize import linear_sum_assignment
REF={'cola':(763,140),'ant1':(1032,138),'ant2':(1178,138),'cuerno':(1389,150),'montado':(337,498),'torso':(917,390),'cabeza':(1348,410),
 'ojo':(764,649),'boca':(1026,651),'parpado':(1309,633),'pata1':(734,857),'pata2':(969,860),'pata3':(1203,859),'pata4':(1415,855)}
names=list(REF)
for f in sorted(glob.glob('kit_*.png')):
  r=f[4:-4]; os.makedirs(r,exist_ok=True)
  im=Image.open(f); k=1536/im.width
  if k!=1: im=im.resize((1536,round(im.height*k)),Image.LANCZOS)
  A=np.array(im); a=A[...,3]>(128 if r in ('cromo_2','cuantico_1') else 20)
  lab,n=ndimage.label((a if r in ('cromo_2','cuantico_1') else ndimage.binary_dilation(a,iterations=3)))
  objs=[(s,i+1) for i,s in enumerate(ndimage.find_objects(lab)) if (lab[s]==i+1).sum()>800]
  C=np.array([[((s[1].start+s[1].stop)/2-REF[nm][0])**2+((s[0].start+s[0].stop)/2-REF[nm][1])**2 for nm in names] for s,_ in objs])**.5
  ri,ci=linear_sum_assignment(C); got={}
  for i,j in zip(ri,ci):
    if C[i,j]>180: continue
    s,kk=objs[i]; m=ndimage.binary_dilation(lab[s]==kk,iterations=2)&(A[s][...,3]>0); cr=A[s].copy(); cr[...,3]=np.where(m,cr[...,3],0)
    Image.fromarray(cr).save(f'{r}/{names[j]}.png'); got[names[j]]=int(C[i,j])
  extra=[ (s[1].start,s[0].start,(lab[s]==kk).sum()) for idx,(s,kk) in enumerate(objs) if idx not in ri or C[idx,ci[list(ri).index(idx)]]>180]
  print(r,'faltan',[x for x in names if x not in got],'lejos',{a:b for a,b in got.items() if b>90},'extra',extra)
