# Censo 1963/64, resultados generales, cuadro 3. Paso 3: asigna cada numero a su agrupacion y controla sumas.
import json, re, numpy as np, collections, sys
from t63 import JUR, cand_tess
T=json.load(open('tok63.json')); T.update(json.load(open('tok63_b.json')))
LV=['estab','personal','obreros','hp_primarios','hp_electricos']; RV=['estab63','e_comprada','e_producida','horas','sueldos','combustibles','materias','produccion']
COD=[str(k) for k in range(20,40)]
def slope(p):
    """inclinacion del texto: la que mejor agrupa los renglones"""
    pts=np.array([(r[0],(r[4]+r[5])/2) for kk,v in T[str(p)].items() if kk!='_m' for r in v if r[3]!='-' and len(str(r[1]))>=2]); best=(0,0)
    for s in np.arange(-0.025,0.0251,0.0005):
        h=np.histogram(pts[:,0]-s*pts[:,1],bins=np.arange(600,3300,6))[0]; sc=(h.astype(float)**2).sum()
        if sc>best[0]: best=(sc,s)
    return best[1]
def filas(p):
    s=slope(p); t=T[str(p)]; left=(p%2==1); key='estab' if left else 'codigo'
    Y=lambda r: r[0]-s*(r[4]+r[5])/2
    if left:
        e=[r for r in t['estab'] if (r[2]>=0.5 or r[3]=='-') and 745<r[0]<3075]; ys=sorted(Y(r) for r in e); ys=[y for i,y in enumerate(ys) if i==0 or y-ys[i-1]>20]
        return s,ys
    c=sorted((Y(r),r[1]) for r in t['codigo'] if 20<=r[1]<=39 and len(re.sub(r'\D','',r[3]))==2)
    return s,c
def tabla(p,rowy,s,names):
    """rowy: dict fila->y enderezada. Devuelve {var:{fila:[valor,conf,tocado,texto]}} y sobrantes"""
    t=T[str(p)]; out={n:{} for n in names}; ks=list(rowy); ya=np.array([rowy[k] for k in ks])
    for n in names:
        for r in t[n]:
            y=r[0]-s*(r[4]+r[5])/2; i=int(np.argmin(abs(ya-y)))
            if abs(ya[i]-y)>15: continue
            k=ks[i]
            if k in out[n] and (out[n][k][1]>=r[2] and out[n][k][3]!='-'): continue
            out[n][k]=[r[1],r[2],r[6],r[3],r[0],r[7],r[4],r[5]]
    return out
if __name__=='__main__':
    # plantillas de posiciones de fila (relativas a la primera), de las paginas completas
    FL={p:filas(p) for p in range(19,72,2)}; FR={p:filas(p) for p in range(20,73,2)}
    TL=np.median([np.array(y)-y[0] for s,y in FL.values() if len(y)==21],axis=0)
    okR=[np.array([y for y,_ in c]) for s,c in FR.values() if [v for _,v in c]==list(range(20,40))]
    TR=np.median([y-y[0] for y in okR],axis=0)
    print('paginas con 21 filas a la izquierda:',sum(len(y)==21 for s,y in FL.values()),' con 20 codigos a la derecha:',len(okR))
    D={}
    for p,j in JUR.items():
        # pagina derecha: las filas salen de la columna de codigos (20 a 39)
        s2,c=FR[p+1]; got={v:y for y,v in c}; ry={}
        for v in range(20,40):
            if v in got: ry[str(v)]=got[v]
            else:
                near=min(got,key=lambda q:abs(q-v)); ry[str(v)]=got[near]+TR[v-20]-TR[near-20]
        t=T[str(p+1)]; cl=collections.defaultdict(set)
        for n in RV:
            for r in t[n]:
                y=r[0]-s2*(r[4]+r[5])/2
                if y>ry['39']+50 and r[3]!='-' and r[2]>0.5: cl[int(round(y/12))].add(n)
        big=[q for q in cl if len(cl[q]|cl.get(q+1,set()))>=3]
        ry['T']=(min(big)*12+6) if big else ry['39']+115
        # pagina izquierda: si no aparecen las 21 filas, se usa el dibujo de filas de la pagina derecha
        s,ys=FL[p]; nl=len(ys)
        if len(ys)!=21:
            P=np.array([ry[q] for q in COD+['T']]); best=(-1,None)
            for sc in (0.99,0.995,1.0,1.005,1.01):
                for y in ys:
                    for q in range(21):
                        pr=sc*P+(y-sc*P[q]); m=sum(np.min(abs(pr[:,None]-np.array(ys)[None,:]),axis=0)<10)
                        if m>best[0]: best=(m,pr)
            print(' ',j,'izquierda: filas',len(ys),'-> dibujo de la derecha, coinciden',best[0]); ys=list(best[1])
        L=tabla(p,dict(zip(COD+['T'],ys)),s,LV)
        R=tabla(p+1,ry,s2,RV)
        D[j]=dict(L,**R); D[j]['_n']=[int(nl),int(len(c))]
    json.dump(D,open('tab63.json','w'),default=float)
    for j,d in D.items():
        msg=[]
        for n in LV+RV:
            e=d['estab' if n in LV else 'estab63']; c=d[n]
            sec=[k for k in COD if e.get(k,[0])[0]>0 and k not in c]
            sm=sum(v[0] for k,v in c.items() if k!='T'); tt=c.get('T',[None])[0]
            if tt is None: msg.append(f'{n[:6]} sinT')
            elif sm!=tt and not (sec and 0<tt-sm): msg.append(f'{n[:6]} {sm-tt}'+('s' if sec else ''))
        print('%-32s'%j,d['_n'],'|',' ; '.join(msg) if msg else 'OK')
