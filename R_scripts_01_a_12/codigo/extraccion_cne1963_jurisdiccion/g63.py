# Censo 1963/64, resultados generales, cuadro 3. Paso 2: lector de formas por franja y armado de filas por agrupacion.
import json, glob, re, sys, numpy as np, collections, cv2
from PIL import Image
from glifos import *
from r63 import reglas
JUR={19:'TOTAL DEL PAIS',21:'Capital Federal',23:'Buenos Aires',25:'Partidos del Gran Buenos Aires',27:'Demas partidos de Buenos Aires',29:'Catamarca',31:'Cordoba',33:'Corrientes',35:'Chaco',37:'Chubut',
     39:'Entre Rios',41:'Formosa',43:'Jujuy',45:'La Pampa',47:'La Rioja',49:'Mendoza',51:'Misiones',53:'Neuquen',55:'Rio Negro',57:'Salta',59:'San Juan',61:'San Luis',63:'Santa Cruz',65:'Santa Fe',
     67:'Santiago del Estero',69:'Tucuman',71:'Tierra del Fuego'}
COD=list(range(20,40))
def cargar(p):
    s=json.load(open(f'g63/s_{p}.json')); a=np.array(Image.open(f'g63/g-{p}.png').convert('L')); H,W=a.shape
    b=((a<150)*255).astype(np.uint8); v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((45,1),np.uint8)); a[v>0]=int(np.median(a))
    return s,a
STR={}; knn=KNN()
pages=sorted(int(f.split('_')[-1][:-5]) for f in glob.glob('g63/s_*.json'))
for p in pages:
    s,a=cargar(p)
    for nm,st in s['strips'].items():
        xa,xb=max(0,st['x'][0]-3),st['x'][1]+5; img=a[s['y0']:s['y1'],xa:xb]; cs=comps(img,thr=150)
        hs=[c['h'] for c in cs if c['h']>15]
        if len(hs)<3: STR[(p,nm)]=dict(L=[],hd=24,wd=16); continue
        hd=float(np.median(hs)); wd=float(np.median([c['w'] for c in cs if c['h']>0.8*hd]))
        L=lines_of(cs,hd); STR[(p,nm)]=dict(L=L,hd=hd,wd=wd)
        ln=[]
        for t,y,xl,xr in sorted(st['tess'],key=lambda z:z[1]):
            if ln and abs(ln[-1][0]-y)<16: ln[-1][1].append((xl,t))
            else: ln.append([y,[(xl,t)]])
        for y,ts in ln:
            txt=''.join(t for _,t in sorted(ts))
            near=[l for l in L if abs(l['y']+s['y0']-y)<14]
            if not near or not txt.isdigit(): continue
            dig=[c for c in near[0]['c'] if c['h']>=0.7*hd]
            if len(dig)!=len(txt) or any(c['w']>1.45*wd for c in dig): continue
            for c,ch in zip(dig,txt): knn.add(norm(c['m']),ch)
knn.fit(); print('ejemplos por digito',sorted(collections.Counter(knn.y).items()))
rng=np.random.default_rng(0); idx=rng.choice(len(knn.y),min(3000,len(knn.y)),replace=False); err=collections.Counter()
for i in idx:
    d,sm,_=knn.pred(knn.A[i],skip=i)
    if d!=knn.Y[i]: err[(str(knn.Y[i]),str(d))]+=1
print('error dejando uno afuera: %.2f %%'%(100*sum(err.values())/len(idx)),dict(err))
READ={}
for (p,nm),st in STR.items():
    s=json.load(open(f'g63/s_{p}.json')); rows=[]
    for l in st['L']:
        hd,wd=st['hd'],st['wd']; cs=[c for c in l['c'] if c['h']<=1.5*hd]
        dash=[c for c in cs if c['h']<0.5*hd and c['w']>=1.6*c['h'] and c['w']>0.45*wd]
        cs=[c for c in cs if c not in dash and not (c['h']<0.3*hd and c['w']<0.3*wd)]
        t=''; cf=1.0; n=len(cs)
        for i,c in enumerate(cs):
            pos=i-n      # posicion contada desde la derecha
            if c['h']<0.64*hd or (pos in (-4,-8,-12) and c['h']<0.84*hd): t+='.'; continue
            d,sm,_=knn.pred(norm(c['m'])); t+=str(d); cf=min(cf,sm)
        d=re.sub(r'\D','',t)
        if d and len(d)<=12: rows.append([l['y']+s['y0'],int(d),round(cf,3),t])
        elif dash: rows.append([l['y']+s['y0'],0,1.0,'-'])
    READ.setdefault(p,{})[nm]=rows
json.dump({str(p):v for p,v in READ.items()},open('glifos63.json','w'))
for nm,rows in READ[21].items(): print(nm,[r[1] for r in rows])
for nm,rows in READ[64].items(): print(nm,[r[1] for r in rows])
np.savez('knn63.npz',X=np.array(knn.X,np.float32),y=np.array(knn.y))
