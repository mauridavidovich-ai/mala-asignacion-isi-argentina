import sys, itertools; sys.path.insert(0,".")
from lib import *
import pandas as pd
C=["cod","estab","prop","fam","rem_prod","calif","nocalif","rem_noprod","s_tot","s_cal","s_nocal","s_noprod","prod"]
rows=[]; ult=None
for pg in ["161","162","163","164"]:
    cen,rs=leer(pg,13,cen0=ult)
    if cen is None: print("sin centros",pg); continue
    ult=cen; rows+=rs
recs=[]
for r in rows:
    c=r["cand"]; rec=dict(page=r["page"],y=r["y"])
    for j,n in enumerate(C): rec[n]=uniq(c[j])[0] if c[j] else None
    rec["ok_e"]=False
    for e,f,g in itertools.product(uniq(c[4])[:3] or [None],uniq(c[5])[:3] or [None],uniq(c[6])[:3] or [None]):
        if None not in (e,f,g) and e==f+g: rec.update(rem_prod=e,calif=f,nocalif=g,ok_e=True); break
    rec["cands"]={n:uniq(c[j])[:3] for j,n in enumerate(C) if n in("estab","prop","fam","rem_prod","rem_noprod","prod")}
    recs.append(rec)
D=pd.DataFrame(recs); D["ncols"]=D[C[1:]].notna().sum(axis=1); D=D[D.ncols>=2].reset_index(drop=True)
def suma_ok(r,cur,n):
    v=[x[n] for x in cur if pd.notna(x[n])]
    return pd.notna(r[n]) and len(v)>=2 and abs(r[n]-sum(v))<=2
blo=[]; cur=[]; div=30
D=D[~((D.cod.isna())&(D.ncols<8))].reset_index(drop=True)          # ruido del encabezado
nac=D.iloc[0] if D.iloc[0].estab and D.iloc[0].estab>100000 else None
if nac is not None: D=D.iloc[1:].reset_index(drop=True)
for _,r in D.iterrows():
    por_codigo = pd.notna(r.cod) and div<r.cod<=39 and r.cod>=31 and r.ncols>=7
    por_suma = len(cur)>=3 and sum(suma_ok(r,cur,n) for n in ["estab","rem_prod","prop","rem_noprod","prod"])>=2
    if (por_codigo or por_suma) and div<39: div=int(r.cod) if por_codigo else div+1; blo.append((div,r,cur)); cur=[]
    else: cur.append(r)
print("divisiones:",[b[0] for b in blo],"| filas restantes:",len(cur))
out=[]
VARS=["estab","prop","fam","rem_prod","rem_noprod","prod"]
for div,tot,rs in blo:
    last=0; filas=[]
    for r in rs:
        c=int(r.cod) if pd.notna(r.cod) and 1<=r.cod<=16 and r.cod>last else min(last+1,16); last=c
        pers=sum(x for x in [r.prop,r.fam,r.rem_prod,r.rem_noprod] if pd.notna(x))
        filas.append(dict(division=div,escala=c,estab=r.estab,prop=r.prop,fam=r.fam,rem_prod=r.rem_prod,rem_noprod=r.rem_noprod,pers=pers,prod=r["prod"],ok_e=r.ok_e))
    tp=sum(x for x in [tot.prop,tot.fam,tot.rem_prod,tot.rem_noprod] if pd.notna(x))
    g=pd.DataFrame(filas)
    difs={n:int(g[n].sum()-tot[n]) for n in VARS if pd.notna(tot[n])}; difs["pers"]=int(g.pers.sum()-tp)
    print(f"  división {div}: {len(g)} escalas | diferencias con el total:",difs)
    out+=filas; out.append(dict(division=div,escala=0,estab=tot.estab,prop=tot.prop,fam=tot.fam,rem_prod=tot.rem_prod,rem_noprod=tot.rem_noprod,pers=tp,prod=tot["prod"],ok_e=tot.ok_e))
O=pd.DataFrame(out); O.to_csv("c3e_division_escala.csv",index=False)
t=O[O.escala==0]; print("suma de divisiones: estab %d, personal %d (total nacional del cuadro 1a: 126.388 y 1.525.221)"%(t.estab.sum(),t.pers.sum()))
