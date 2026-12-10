# Censo 1963/64, resultados generales, cuadro 3. Paso 3: ubica cada fila por agrupacion y controla las sumas.
import json, re, numpy as np, collections, itertools, sys
JUR={19:'TOTAL DEL PAIS',21:'Capital Federal',23:'Buenos Aires',25:'Partidos del Gran Buenos Aires',27:'Demas partidos de Buenos Aires',29:'Catamarca',31:'Cordoba',33:'Corrientes',35:'Chaco',37:'Chubut',
     39:'Entre Rios',41:'Formosa',43:'Jujuy',45:'La Pampa',47:'La Rioja',49:'Mendoza',51:'Misiones',53:'Neuquen',55:'Rio Negro',57:'Salta',59:'San Juan',61:'San Luis',63:'Santa Cruz',65:'Santa Fe',
     67:'Santiago del Estero',69:'Tucuman',71:'Tierra del Fuego'}
ROWS=[str(k) for k in range(20,40)]+['T']
LV=['estab','personal','obreros','hp_primarios','hp_electricos']; RV=['estab63','sueldos','combustibles','materias','produccion']
G=json.load(open('glifos63.json'))
def clusters(p):
    ys=sorted((r[0],nm) for nm,rows in G[str(p)].items() for r in rows); cl=[]
    for y,nm in ys:
        if cl and y-cl[-1][-1][0]<16: cl[-1].append((y,nm))
        else: cl.append([(y,nm)])
    return [(float(np.mean([y for y,_ in c])),len({n for _,n in c})) for c in cl]
def template(pages):
    T=[]
    for p in pages:
        c=[y for y,n in clusters(p) if n>=3]
        if len(c)==21: T.append(np.array(c)-c[0])
    return np.median(np.array(T),axis=0),len(T)
TL,nl=template(range(19,72,2)); TR,nr=template(range(20,73,2))
def fit(p,T):
    c=clusters(p); big=[y for y,n in c if n>=3]; ytot=big[-1] if big else None
    T=T[:20]; ys=np.array([y for y,n in c if n>=2 and (ytot is None or y<ytot-30)]); best=(-1,None)
    for s in (0.985,0.99,0.995,1.0,1.005,1.01,1.015):
        for y in ys:
            for k in range(len(T)):
                o=y-s*T[k]; pr=s*T+o
                m=sum(np.min(abs(pr[:,None]-ys[None,:]),axis=0)<12)
                # la fila de totales debe coincidir con el ultimo grupo de numeros
                if m>best[0]: best=(m,pr)
    return np.append(best[1],ytot if ytot is not None else best[1][-1]+100),best[0],len(ys)
def cand_tess(p,nm):
    s=json.load(open(f'g63/s_{p}.json')); ln=[]
    for t,y,xl,xr in sorted(s['strips'].get(nm,{}).get('tess',[]),key=lambda z:z[1]):
        if ln and abs(ln[-1][0]-y)<16: ln[-1][1].append((xl,t))
        else: ln.append([y,[(xl,t)]])
    return [(y,int(''.join(t for _,t in sorted(ts)))) for y,ts in ln if ''.join(t for _,t in sorted(ts)).isdigit() and len(''.join(t for _,t in sorted(ts)))<=10]
if __name__=='__main__':
    print('plantillas: paginas completas',nl,nr)
    D={}
    for p,j in JUR.items():
        D[j]={}
        for pp,T,V in ((p,TL,LV),(p+1,TR,RV)):
            pr,m,n=fit(pp,T)
            for nm in V:
                cells={}
                for y,v,cf,t in G[str(pp)].get(nm,[]):
                    k=int(np.argmin(abs(pr-y)))
                    if abs(pr[k]-y)<16: cells.setdefault(ROWS[k],collections.Counter())[v]+=3.0 if cf>=0.75 else 1.5
                for y,v in cand_tess(pp,nm):
                    k=int(np.argmin(abs(pr-y)))
                    if abs(pr[k]-y)<16: cells.setdefault(ROWS[k],collections.Counter())[v]+=1.0
                D[j][nm]={k:[[v,s] for v,s in c.most_common(4)] for k,c in cells.items()}
            D[j]['_fit_'+('L' if V is LV else 'R')]=[float(m),n]
    json.dump(D,open('cand63.json','w'))
    for j,d in D.items():
        msg=[]
        for nm in LV+RV:
            c=d[nm]; s=sum(v[0][0] for k,v in c.items() if k!='T'); t=c.get('T',[[None]])[0][0]
            if s!=t: msg.append(f"{nm[:6]} {s-(t or 0) if t else 'sinT'}")
        print('%-32s'%j,d['_fit_L'],d['_fit_R'],'|',' ; '.join(msg) if msg else 'OK')
