# Aplica el lector de formas a las franjas de 1954. Entrena con las lineas en que tres lecturas opticas coinciden.
import json, glob, re, sys, numpy as np, collections
from PIL import Image
from glifos import *
exec(open('ocr54e.py').read().split("if __name__")[0].split("import pytesseract")[1].split("def reglas")[0]) if False else None
import cv2
def reglas(a):
    b=((a<128)*255).astype(np.uint8)
    h=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,60),np.uint8)); v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((30,1),np.uint8))
    v=cv2.dilate(v,np.ones((1,3),np.uint8)); m=cv2.dilate(((v>0)|(h>0)).astype(np.uint8),np.ones((3,3),np.uint8))
    out=a.copy(); out[m>0]=255
    return out
FULL=re.compile(r'\d{1,3}(\.\d{3})*')
pages=[f.split('_')[-1][:-5] for f in sorted(glob.glob('i54/e_*.json'))]
STR={}; knn=KNN(); HD=[]; WD=[]
for p in pages:
    e=json.load(open(f'i54/e_{p}.json')); m=json.load(open(f'i54/m_{p}.json')); x0,y0,y1=m['x0'],m['y0'],m['y1']
    a=np.array(Image.open(f'i54/pg-{p}.png').convert('L')); cl=reglas(a[y0:y1,x0:])
    for si,s in enumerate(e['strips']):
        xa,xb=int(s['x'][0]-x0),int(s['x'][1]-x0); img=cl[:,xa:xb]; cs=comps(img)
        hs=[c['h'] for c in cs if c['h']>12]
        if len(hs)<5: continue
        hd=float(np.median(hs)); wd=float(np.median([c['w'] for c in cs if c['h']>0.8*hd])); HD.append(hd); WD.append(wd)
        L=lines_of(cs,hd)
        STR[(p,si)]=dict(L=L,hd=hd,wd=wd,y0=y0)
        # consenso de las lecturas con lista blanca
        per=collections.defaultdict(list)
        for n in ('best','full','fast13'):
            ln=[]
            for t,y,xl,xr in sorted(s['passes'][n],key=lambda z:z[1]):
                if ln and abs(ln[-1][0]-y)<16: ln[-1][1].append((xl,t))
                else: ln.append([y,[(xl,t)]])
            for y,ts in ln: per[n].append((y,''.join(t for _,t in sorted(ts))))
        for l in L:
            yy=l['y']+y0; txt=[]
            for n in per:
                c=[t for y,t in per[n] if abs(y-yy)<14]
                if c: txt.append(c[0].strip('.-'))
            if len(txt)<3 or len(set(txt))!=1 or not FULL.fullmatch(txt[0]): continue
            dig=[c for c in l['c'] if c['h']>=0.7*hd]
            s0=txt[0].replace('.','')
            if len(dig)!=len(s0) or any(c['w']>1.45*wd for c in dig): continue
            for c,ch in zip(dig,s0): knn.add(norm(c['m']),ch)
knn.fit(); print('ejemplos por digito',sorted(collections.Counter(knn.y).items()),'alto',round(np.median(HD),1),'ancho',round(np.median(WD),1))
# validacion dejando uno afuera (muestra)
rng=np.random.default_rng(0); idx=rng.choice(len(knn.y),min(3000,len(knn.y)),replace=False); err=collections.Counter(); tot=collections.Counter()
for i in idx:
    d,s,_=knn.pred(knn.A[i],skip=i); tot[knn.Y[i]]+=1
    if d!=knn.Y[i]: err[(knn.Y[i],d)]+=1
print('error dejando uno afuera: %.2f %%'%(100*sum(err.values())/len(idx)),dict(err))
out={}
for (p,si),st in STR.items():
    rows=[]
    for l in st['L']:
        t,cf,alt=read_line(l,st['hd'],st['wd'],knn)
        if t: rows.append([l['y']+st['y0'],t,round(cf,3)])
    out.setdefault(p,{})[si]=rows
json.dump(out,open('glifos54.json','w'))
for si in sorted(out['063']): print(si,[r[1] for r in out['063'][si]])
