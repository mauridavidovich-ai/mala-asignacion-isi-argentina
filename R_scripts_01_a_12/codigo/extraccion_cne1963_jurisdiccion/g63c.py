# Censo 1963/64, resultados generales (1c1963_2.pdf), cuadro 3. Paso 2: lectura numero por numero.
# Cada componente se asigna a la columna segun las lineas verticales del cuadro (ajustadas con una curva,
# porque la pagina esta apenas girada); dentro de cada columna y renglon se arma el numero con el lector
# de formas entrenado con la tipografia del propio volumen (glifos.py, knn63.npz).
# Salida: tok63.json {pagina: {columna: [[y, valor, confianza, texto, xizq, xder, toca_linea, ceros_rotos]]}}
import json, glob, re, sys, numpy as np, collections, cv2
from PIL import Image
from glifos import *
LN=['estab','personal','obreros','hp_primarios','hp_electricos']
RN=['estab63','e_comprada','e_producida','horas','sueldos','combustibles','materias','produccion','codigo']
z=np.load('knn63.npz'); knn=KNN(); knn.X=list(z['X']); knn.y=list(z['y']); knn.fit()
def pagina(p):
    s=json.load(open(f'g63/s_{p}.json')); a=np.array(Image.open(f'g63/g-{p}.png').convert('L')); H,W=a.shape; left=s['left']
    # fondo local (las paginas se oscurecen hacia el lomo): se lleva todo a fondo 200
    bgl=cv2.medianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),31); bgl=cv2.resize(bgl,(W,H),interpolation=cv2.INTER_LINEAR)
    a=np.clip(a.astype(np.int16)-bgl.astype(np.int16)+200,0,255).astype(np.uint8)
    b=((a<150)*255).astype(np.uint8); v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((45,1),np.uint8))
    h=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,90),np.uint8)); bg=int(np.median(a)); a=a.copy(); a[(v>0)|(h>0)]=bg
    v2=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((29,1),np.uint8)); band=np.zeros((H,W),bool)
    RL=s['rules'][:6] if left else (s['rules'][1:] if len(s['rules'])==9 else s['rules']); curv=[]
    for ra,rb in RL:
        xa,xb=max(0,ra-8),min(W,rb+8); ys,xs=np.where(v[:,xa:xb]>0)
        if len(ys)<200: curv.append(np.array([0,0,(ra+rb)/2])); continue
        co=np.polyfit(ys,xs+xa,2); curv.append(co); yy=np.arange(max(0,ys.min()-60),min(H,ys.max()+60)); xc=np.polyval(co,yy)
        hw=3+int(round(np.median((v[ys.min():ys.max(),xa:xb]>0).sum(axis=1))/2))
        for y,x in zip(yy,xc): band[y,max(0,int(round(x))-hw):int(round(x))+hw+1]=True
    a[band&(v2>0)]=bg
    y0,y1=s['y0'],s['y1']; names=LN if left else RN
    cs=comps(a[y0:y1],thr=150)
    hs=[c['h'] for c in cs if 15<c['h']<45]; hd=float(np.median(hs)); wd=float(np.median([c['w'] for c in cs if 0.8*hd<c['h']<1.3*hd]))
    keep=[]
    for c in cs:
        if c['h']>1.5*hd or c['w']>8*wd: continue
        yc=(c['y0']+c['y1'])/2+y0; xc=(c['x0']+c['x1'])/2; rx=[float(np.polyval(co,yc)) for co in curv]
        k=int(np.searchsorted(rx,xc))
        if left:
            if k==0 or k>5: continue
            c['col']=k-1
        else:
            if (k==0 and (xc<rx[0]-200 or c['x0']<22 or c['x1']>rx[0]-14)) or (k==8 and xc>rx[7]+170): continue
            c['col']=k
        ov=band[c['y0']+y0:c['y1']+y0,c['x0']:c['x1']].mean()
        if ov>0.5 and c['w']<=0.6*wd and c['h']>0.3*hd: continue          # resto de linea vertical
        c['ov']=ov>0; keep.append(c)
    # paso de la maquina: distancia tipica entre digitos vecinos
    big=sorted([c for c in keep if c['h']>=0.7*hd],key=lambda c:((c['y0']+c['y1'])//(hd*1.2),c['x0']))
    df=[(q['x0']+q['x1'])/2-(c['x0']+c['x1'])/2 for c,q in zip(big,big[1:]) if abs(c['y0']-q['y0'])<0.4*hd]
    df=[d for d in df if 0.9*wd<d<1.7*wd]; pitch=float(np.median(df)) if len(df)>30 else 1.28*wd
    out={n:[] for n in names}; out['_m']=[hd,wd,pitch]
    for ci,nm in enumerate(names):
        cc=[c for c in keep if c['col']==ci]; L=lines_of(cc,hd)
        used={id(c) for l in L for c in l['c']}
        for c in sorted([c for c in cc if id(c) not in used and c['h']<0.5*hd and c['w']>=1.6*c['h'] and c['w']>0.45*wd],key=lambda c:c['y0']):
            L.append(dict(y=(c['y0']+c['y1'])/2,c=[c]))
        for l in L:
            tk=sorted(l['c'],key=lambda c:c['x0'])
            dash=[c for c in tk if c['h']<0.5*hd and c['w']>=1.6*c['h'] and c['w']>0.45*wd]
            dg=[c for c in tk if c not in dash and not (c['h']<0.3*hd and c['w']<0.3*wd and False)]
            bigs=[c for c in dg if c['h']>=0.64*hd]
            if not bigs:
                if dash: c=dash[0]; out[nm].append([round((c['y0']+c['y1'])/2+y0,1),0,1.0,'-',int(c['x0']),int(c['x1']),False,0])
                continue
            xr0=(bigs[-1]['x0']+bigs[-1]['x1'])/2; yy=float(np.mean([(c['y0']+c['y1'])/2 for c in bigs]))+y0; t=''; cf=1.0; rot=0; cells={}
            for c in dg:
                pos=int(round((xr0-(c['x0']+c['x1'])/2)/pitch))        # 0 = ultimo digito
                if pos<0: continue
                sep=pos in (3,7,11)
                if c['h']<0.64*hd:
                    if sep or c['h']<0.3*hd or c['w']<0.3*wd or abs((c['y0']+c['y1'])/2+y0-yy)>0.45*hd and c['h']<0.4*hd: continue
                    if pos in cells: continue
                    cells[pos]=('0',0.4); rot+=1; continue                # cero impreso a medias
                if sep and c['h']<0.84*hd: continue
                m=c['m']; nn=max(1,int(round(c['w']/pitch))) if c['w']>1.45*wd else 1
                for i in range(nn):
                    xa=int(round(c['w']*i/nn)); xb=int(round(c['w']*(i+1)/nn)); mm=m[:,xa:xb]
                    ys=np.where(mm.any(axis=1))[0]; xs=np.where(mm.any(axis=0))[0]
                    if len(ys)==0: continue
                    d,sm,a2=knn.pred(norm(mm[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1])); cells[pos+(nn-1-i)+(0.0 if (pos+(nn-1-i)) not in cells else 0.5)]=(str(d),sm if nn==1 else min(sm,0.7))
            # los digitos ocupan celdas seguidas (salvo la del separador): lo que queda a la izquierda de un hueco es ruido
            ks=sorted(cells); okk=[]
            for k in ks:
                prev=okk[-1] if okk else -1
                gap=[q for q in range(int(np.ceil(prev))+1,int(np.floor(k))) if q not in (3,7,11)]
                if okk and (gap or k-prev>2.2): break
                okk.append(k)
            for k in sorted(okk,reverse=True): t+=cells[k][0]; cf=min(cf,cells[k][1])
            if t and len(t)<=12:
                out[nm].append([round(yy,1),int(t),round(cf,3),t,int(tk[0]['x0']),int(tk[-1]['x1']),bool(any(c['ov'] for c in dg)),rot])
    for n in names: out[n].sort()
    return out
if __name__=='__main__':
    pages=[int(x) for x in sys.argv[2:]]; T={}
    for p in pages: T[str(p)]=pagina(p); print(p,T[str(p)]['_m'],flush=True)
    json.dump(T,open(sys.argv[1],'w'))
