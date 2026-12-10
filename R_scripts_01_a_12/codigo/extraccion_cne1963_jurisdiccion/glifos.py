# Lector de digitos por comparacion de formas, entrenado con la propia tipografia del documento.
# Sirve para impresos de ancho fijo (maquina de escribir, listados) donde la lectura optica general falla
# con algun digito. Los ejemplos de cada digito salen de las lineas en que varias lecturas coinciden.
import numpy as np, scipy.ndimage as nd, collections, re
GW,GH=14,20
def comps(img,thr=128,minh=5):
    """componentes conexas de una imagen en gris (fondo claro). Devuelve lista de dicts con caja y mascara."""
    b=img<thr; lab,n=nd.label(b,structure=np.ones((3,3))); out=[]
    for k,s in enumerate(nd.find_objects(lab)):
        h=s[0].stop-s[0].start; w=s[1].stop-s[1].start; m=(lab[s]==k+1)
        if h*w<6 or m.sum()<5: continue
        out.append(dict(y0=s[0].start,y1=s[0].stop,x0=s[1].start,x1=s[1].stop,h=h,w=w,m=m))
    return out
def norm(m):
    """lleva la mascara de un glifo a GWxGH conservando la proporcion (centrado)."""
    from PIL import Image
    h,w=m.shape; sc=min(GW/w,GH/h); nw,nh=max(1,int(round(w*sc))),max(1,int(round(h*sc)))
    im=Image.fromarray((m*255).astype(np.uint8)).resize((nw,nh),Image.BILINEAR)
    out=np.zeros((GH,GW),np.float32); ox,oy=(GW-nw)//2,(GH-nh)//2
    out[oy:oy+nh,ox:ox+nw]=np.asarray(im,np.float32)/255
    return out.ravel()
def lines_of(cs,hd,tol=0.55):
    """agrupa componentes en renglones por la posicion vertical del centro (solo las de tamano de digito marcan renglon)."""
    big=sorted([c for c in cs if c['h']>=0.7*hd],key=lambda c:(c['y0']+c['y1'])/2); L=[]
    for c in big:
        yc=(c['y0']+c['y1'])/2
        if L and abs(L[-1]['y']-yc)<tol*hd: L[-1]['c'].append(c); L[-1]['y']=float(np.mean([(q['y0']+q['y1'])/2 for q in L[-1]['c']]))
        else: L.append(dict(y=yc,c=[c]))
    for c in cs:
        if c['h']>=0.7*hd: continue
        yc=(c['y0']+c['y1'])/2
        for l in L:
            if abs(l['y']-yc)<0.8*hd: l['c'].append(c); break
    for l in L: l['c'].sort(key=lambda c:c['x0'])
    return L
class KNN:
    def __init__(s): s.X=[]; s.y=[]
    def add(s,v,lab): s.X.append(v); s.y.append(lab)
    def fit(s):
        s.A=np.array(s.X,np.float32); s.A/= (np.linalg.norm(s.A,axis=1,keepdims=True)+1e-6); s.Y=np.array(s.y)
    def pred(s,v,k=5,skip=None):
        v=v/(np.linalg.norm(v)+1e-6); sim=s.A@v
        if skip is not None: sim[skip]=-1
        idx=np.argsort(-sim)[:k]; cnt=collections.Counter()
        for i in idx: cnt[s.Y[i]]+=sim[i]
        (a,sa),*rest=cnt.most_common(2)
        return a, float(sim[idx[0]]), (rest[0][0] if rest else None)
def read_line(l,hd,wd,knn,pitch=None,small=0.5):
    """lee un renglon: devuelve (texto, confianza minima, lista de segundas opciones)."""
    out=''; conf=1.0; alt=[]
    for c in l['c']:
        if c['h']<small*hd:
            yc=(c['y0']+c['y1'])/2
            if c['w']>=1.6*c['h'] and c['w']>0.45*wd: out+='-'
            elif c['h']<0.45*hd and c['w']<0.6*wd: out+='.'
            continue
        if c['h']>1.5*hd: continue
        n=max(1,int(round(c['w']/(pitch or wd*1.15)))) if c['w']>1.45*wd else 1
        for i in range(n):
            xa=int(round(c['w']*i/n)); xb=int(round(c['w']*(i+1)/n)); m=c['m'][:,xa:xb]
            ys=np.where(m.any(axis=1))[0]; xs=np.where(m.any(axis=0))[0]
            if len(ys)==0: continue
            m=m[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
            d,s,a2=knn.pred(norm(m)); out+=str(d); conf=min(conf,s); alt.append((len(out)-1,a2,s))
    return out,conf,alt
