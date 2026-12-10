# Resolucion de 1954: elige entre las lecturas de cada celda con (1) las dos identidades contables de la pagina derecha,
# (2) la suma de los 16 grupos contra el total manufacturero de la jurisdiccion y (3) el total del pais por grupo.
import json, itertools, sys, os
from nat54 import NAT, MANUF, G as MAN
D=json.load(open('cand54b.json'))
LCOL=['estab','empleados','obreros','hp_primarios','hp_elec_comprada','hp_elec_propia']
RCOL=['sueldos','materias','materias_nac','materias_ext','combustibles','electricidad','produccion','va']
VARS=['estab','empleados','obreros','hp_primarios','hp_elec_comprada','sueldos','materias','combustibles','electricidad','produccion','va']
ALLV=VARS+['materias_nac','materias_ext']
NEED=['estab','empleados','obreros','hp_primarios','hp_elec_comprada','va']
JUR=list(D.keys())
def cs(j,g,c):
    side,cols=('L',LCOL) if c in LCOL else ('R',RCOL)
    d=D[j].get(side,{}); cl=d.get('cells',{}).get(g); sc=d.get('score',{}).get(g)
    if not cl: return [],[]
    q=cols.index(c); return cl[q],sc[q]
def cands(j,g,c): return cs(j,g,c)[0]
def score(j,g,c,v):
    cl,sc=cs(j,g,c); return sc[cl.index(v)] if v in cl else 0
X={c:{j:{g:(cands(j,g,c)[0] if cands(j,g,c) else 0) for g in MAN} for j in JUR} for c in ALLV}
M={c:{j:list(cands(j,'manufactureras',c)[:4]) for j in JUR} for c in ALLV}
OV=json.load(open('ov54.json')) if os.path.exists('ov54.json') else {}
LOCK=set()
for k,v in OV.items():
    c,j,g=k.split('|')
    if g=='manufactureras': M[c][j]=[v]
    else: X[c][j][g]=v; LOCK.add((c,j,g))
log=[]
IDV=['produccion','materias','combustibles','electricidad','va','materias_nac','materias_ext']
def okid(o): return o[0]-o[1]-o[2]-o[3]==o[4] and o[1]==o[5]+o[6]
for j in JUR:
    for g in MAN:
        cur=[X[c][j][g] for c in IDV]
        if okid(cur): continue
        opts=[]
        for c in IDV:
            if (c,j,g) in LOCK: opts.append([X[c][j][g]])
            else: opts.append((cands(j,g,c)[:4] or [0])+([0] if c in ('combustibles','electricidad','materias_ext','materias_nac') else []))
        best=None
        for o in itertools.product(*opts):
            if okid(o) and o[0]>0:
                sc=sum(score(j,g,c,v) for c,v in zip(IDV,o))
                if best is None or sc>best[0]: best=(sc,o)
        if best:
            for c,v in zip(IDV,best[1]):
                if X[c][j][g]!=v: log.append((c,j,g,X[c][j][g],v,'identidad')); X[c][j][g]=v
def idok(j,g): return okid([X[c][j][g] for c in IDV])
def colres(c): return {g:sum(X[c][j][g] for j in JUR)-NAT[c][MAN.index(g)] for g in MAN}
def rowres(c,j,m=None):
    mm=M[c][j][0] if (M[c][j] and m is None) else m
    return None if mm is None else sum(X[c][j].values())-mm
for c in VARS:
    for it in range(60):
        k=colres(c); ch=False
        for j in JUR:
            for m in (M[c][j][:3] or [None]):
                r=rowres(c,j,m)
                if not r: continue
                # a) una lectura alternativa que cierra a la vez la jurisdiccion y el pais
                for g in MAN:
                    if k[g]!=r or (c,j,g) in LOCK: continue
                    a=X[c][j][g]-r
                    if a<0: continue
                    if a in cands(j,g,c) or sum(1 for gg in MAN if k[gg]==r)==1:
                        log.append((c,j,g,X[c][j][g],a,'jurisdiccion y pais' if a in cands(j,g,c) else 'por sumas')); X[c][j][g]=a
                        if m!=M[c][j][0]: M[c][j]=[m]+[q for q in M[c][j] if q!=m]
                        ch=True; break
                if ch: break
            if ch: break
        if not ch: break
# suma de la jurisdiccion con lecturas alternativas (hasta 3 celdas), solo si cada cambio acerca el total del pais
for c in VARS:
    for it in range(6):
        ch=False
        for j in JUR:
            if not M[c][j]: continue
            vals=X[c][j]; s=sum(vals.values()); k=colres(c)
            if s==M[c][j][0]: continue
            opt=[(g,a-vals[g]) for g in MAN if (c,j,g) not in LOCK and not (c in IDV and idok(j,g)) and k[g]!=0 for a in cands(j,g,c)[1:6]+[0]
                 if a!=vals[g] and abs(k[g]+a-vals[g])<abs(k[g])]
            done=False
            for m in M[c][j][:2]:
                d=m-s
                for n in (1,2,3):
                    sols=[cb for cb in itertools.combinations(opt,n) if len({o[0] for o in cb})==n and sum(o[1] for o in cb)==d]
                    if len(sols)>=1:
                        sols.sort(key=lambda cb:-sum(abs(k[g])-abs(k[g]+dl) for g,dl in cb))
                        for g,dl in sols[0]:
                            log.append((c,j,g,vals[g],vals[g]+dl,'jurisdiccion y pais')); vals[g]+=dl
                        if m!=M[c][j][0]: M[c][j]=[m]+[q for q in M[c][j] if q!=m]
                        done=True; ch=True; break
                if done: break
        if not ch: break
json.dump(dict(X=X,M=M),open('sol54.json','w')); json.dump(log,open('fixlog54.json','w'))
pend=0
for c in VARS:
    k={g:v for g,v in colres(c).items() if v}
    if c in NEED: pend+=len(k)
    print(f"{'*' if c in NEED else ' '} {c:17s} grupos que no cierran con el pais: {len(k):2d}",k if ('-v' in sys.argv and c in NEED) else '')
print('correcciones automaticas',len(log),'| columnas necesarias pendientes',pend,'| filas sin identidad',sum(1 for j in JUR for g in MAN if not idok(j,g)))
