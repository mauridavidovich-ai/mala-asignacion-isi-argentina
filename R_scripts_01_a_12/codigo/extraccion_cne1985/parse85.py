import json, re, itertools, numpy as np, pandas as pd
NUM=re.compile(r"^\d{1,3}(\.\d{3})*$")
def val(t):
    t=t.strip(".").replace("..",".")
    if NUM.match(t): return int(t.replace(".",""))
    return None
def filas(pg):
    d=json.load(open(f"col_{pg}.json")); n=len(d["cols"])
    its=[(x["y"],x["col"],val(x["text"])) for x in d["items"]]
    its=[x for x in its if x[2] is not None]; its.sort()
    rows=[]; cur=[]; y0=None
    for y,c,v in its:
        if y0 is None or y-y0<=20: cur.append((y,c,v)); y0=y if y0 is None else y0
        else: rows.append(cur); cur=[(y,c,v)]; y0=y
        if len(cur)==1: y0=y
    if cur: rows.append(cur)
    out=[]
    for r in rows:
        cand={j:[v for (_,c,v) in r if c==j] for j in range(n)}
        if sum(len(v)>=1 for v in cand.values())>=n-2: out.append(dict(y=np.mean([x[0] for x in r]),cand=cand))
    return out,n
IZQ=["estab","hp","pers","pers_rem","pers_rem_prom","remun"]; DER=["pagos","insumos","impuestos","otros_gastos","prod","reintegros","otros_ing"]
todo=[]
for a,b in [("016","017"),("018","019"),("020","021")]:
    ra,na=filas(a); rb,nb=filas(b)
    print(a,len(ra),"filas |",b,len(rb),"filas")
    for i in range(min(len(ra),len(rb))):
        todo.append(dict(pag=a,izq=ra[i]["cand"],der=rb[i]["cand"]))
print("filas totales:",len(todo))
def uniq(v): return sorted(set(v),key=lambda x:(-v.count(x),x))
# secuencia: TOTAL GENERAL, luego por división: total + 5 escalas
seq=[("TOTAL",0)]+[(d,e) for d in range(31,40) for e in range(0,6)]
print("esperadas:",len(seq))
recs=[]
for (dv,e),r in zip(seq,todo):
    rec=dict(division=dv,escala=e)
    for j,nm in enumerate(IZQ): rec[nm]=uniq(r["izq"][j])
    for j,nm in enumerate(DER): rec[nm]=uniq(r["der"][j])
    recs.append(rec)
# elegir candidatos que cumplan: total de la división = suma de las 5 escalas
final=[]; rep=[]; rep_arreglos=[]
for dv in range(31,40):
    blk=[r for r in recs if r["division"]==dv]
    if len(blk)<6: print("división incompleta",dv,len(blk)); continue
    res=[dict(division=dv,escala=e) for e in range(6)]
    for nm in IZQ+DER:
        cs=[b[nm][:3] if b[nm] else [None] for b in blk]
        ok=False
        for combo in itertools.product(*cs):
            if None in combo: continue
            if abs(combo[0]-sum(combo[1:]))<=2: ok=True; break
        if not ok:
            combo=[c[0] for c in cs]
            # reparación por suma: un solo dígito mal leído en una sola celda
            if None not in combo:
                dif=combo[0]-sum(combo[1:]); arreglos=[]
                for k in range(6):
                    nuevo=combo[k]-dif if k==0 else combo[k]+dif
                    a,b=str(combo[k]),str(nuevo)
                    if nuevo>0 and len(a)==len(b) and sum(x!=y for x,y in zip(a,b))==1: arreglos.append((k,nuevo))
                if len(arreglos)>1:
                    enc=[(k,nv) for k,nv in arreglos if nv in blk[k][nm]]
                    if len(enc)==1: arreglos=enc
                if len(arreglos)==1:
                    k,nuevo=arreglos[0]; combo=list(combo); combo[k]=nuevo; ok=True; rep_arreglos.append((dv,nm,k,nuevo))
        for k in range(6): res[k][nm]=combo[k]; res[k]["ok_"+nm]=ok
        rep.append((dv,nm,ok, None if None in combo else combo[0]-sum(combo[1:])))
    final+=res
F=pd.DataFrame(final); F.to_csv("cne1985_cuadro6_division_escala_bruto.csv",index=False)
bad=[(d,n,dif) for d,n,ok,dif in rep if not ok]
print("reparadas por suma (división, variable, fila, valor):",rep_arreglos)
print("columnas por división que cierran:",sum(ok for _,_,ok,_ in rep),"de",len(rep)); print("no cierran:",bad)
tg=recs[0]; print("TOTAL GENERAL leído:",{k:(v[0] if v else None) for k,v in tg.items() if k not in("division","escala")})
print("suma de divisiones:",{nm:int(F[F.escala==0][nm].sum()) for nm in ["estab","pers","remun","prod"]})

print()
for d,n,dif in bad:
    if n in ("pers","remun","prod","insumos","pagos","hp"):
        blk=[r for r in recs if r["division"]==d]
        print(d,n,"dif",dif,"|"," ; ".join(str(b[n][:4]) for b in blk))
