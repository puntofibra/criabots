import json,os,numpy as np
from PIL import Image
CR=json.load(open('/home/claude/work/cromo.json')); ch0=CR['chasis']; S=ch0['S']; S['cola']=[120,535]
REG=json.load(open('reg.json')); DST='/home/claude/criaturix/img/robots'
P0={'pata3':(182,473),'pata4':(498,478),'torso':(136,275),'pata1':(96,505),'pata2':(356,485),'ant1':(378,94),'cabeza':(406,242),'ojo':(485,322),'boca':(420,409),'cuerno':(561,136),'ant2':(422,77)}
piv={p[0]:(p[1],p[2]) for p in ch0['patas']}
def save(im,raza,name):
  os.makedirs(f'{DST}/{raza}',exist_ok=True); w,h=im.size
  im.resize((round(w*.75),round(h*.75)),Image.LANCZOS).save(f'{DST}/{raza}/{name}.webp','WEBP',quality=90,method=6); return w,h
def cola_box(im):
  im=im.transpose(Image.FLIP_LEFT_RIGHT); a=np.array(im)[...,3]>60; h,w=a.shape
  reg=a[int(h*.6):, int(w*.65):]; ys,xs=np.where(reg); ax,ay=xs.mean()+int(w*.65), ys.mean()+int(h*.6)
  # girar alrededor del enganche para que la cola quede levantada, como la de Manu
  R=int(max(w,h)*1.2); c=Image.new('RGBA',(2*R,2*R),(0,0,0,0)); c.alpha_composite(im,(int(R-ax),int(R-ay)))
  c=c.rotate(ROT,resample=Image.BICUBIC); bb=c.getchannel('A').getbbox(); c=c.crop(bb)
  return c,[bb[0]-R,bb[1]-R,c.width,c.height]
NR={}
ROT=-32
def chasis(raza,src):   # src: dict nombre->(img,x,y)
  T=src['torso']; H=src['cabeza']
  save(T[0],raza,'torso'); save(H[0],raza,'cabeza')
  patas=[]
  for n,lej in (('pata3',1),('pata4',1),('pata1',0),('pata2',0)):
    im,x,y=src[n]; save(im,raza,n); px,py=piv[n]; patas.append([n,px,py,x-px,y-py,im.width,im.height,lej])
  return {'torso':[T[1],T[2],T[0].width,T[0].height],'cabeza':[H[1],H[2],H[0].width,H[0].height],'patas':patas,'parpado':ch0['parpado'],'S':S,
          'suelo':ch0['suelo'],'x0':ch0['x0'],'x1':ch0['x1'],'top':ch0['top'],'xl':35}
def piezas(raza,v,src,pz):
  for n in ('ojo','boca','cuerno','ant1','ant2'):
    if n not in src: continue
    im,x,y=src[n]; save(im,raza,f'{n}_{v}'); s=S['ant'][0] if n=='ant1' else S['ant'][1] if n=='ant2' else S[n]
    pz[f'{n}_{v}']=[round(x-s[0],1),round(y-s[1],1),im.width,im.height]
def kit(d):
  return {n:(Image.open(f'{d}/m/{n}.png'),v[0],v[1]) for n,v in REG[d].items()}
G='/home/claude/work/g0'
guide={n:(Image.open(f'{G}/{n}.png') if n!='ant2' else Image.open(f'{G}/ant2.png').rotate(-15,expand=True,resample=Image.BICUBIC),p[0],p[1]) for n,p in P0.items()}
for raza in ['cromo','plasma','voltio','bio','cuantico','sombra']:
  os.system(f'rm -rf {DST}/{raza}')
  k1=guide if raza=='cromo' else kit(f'{raza}_1'); k2=kit(f'{raza}_2')
  ch=chasis(raza,k1); pz={}
  piezas(raza,'1',k1,pz); piezas(raza,'2',k2,pz)
  if raza=='cromo':
    im,b=cola_box(Image.open('cromo_2/cola.png')); save(im,raza,'cola_1'); pz['cola_1']=[round(x,1) for x in b[:2]]+b[2:]
    cm=Image.open(f'{G}/cola_manu.png'); save(cm,raza,'cola_2'); pz['cola_2']=[35-S['cola'][0],285-S['cola'][1],cm.width,cm.height]
  else:
    for v in '12':
      im,b=cola_box(Image.open(f'{raza}_{v}/cola.png')); save(im,raza,f'cola_{v}'); pz[f'cola_{v}']=[round(x,1) for x in b[:2]]+b[2:]
  NR[raza]={'chasis':ch,'piezas':pz}
r=lambda o: json.loads(json.dumps(o),parse_float=lambda x:round(float(x),1))
json.dump(r(NR),open('NR.json','w'),separators=(',',':')); print('ok', os.popen(f'du -sh {DST}').read())
