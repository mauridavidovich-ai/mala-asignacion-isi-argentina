import sys, itertools; sys.path.insert(0,".")
from lib import *
import pandas as pd
C=["cod","mat","comb","energ","pagos","imp","insumos","prod","rem_trab","rem_cap","va"]
rows=[]; ult=None
for pg in [str(p) for p in range(123,135)]:
    cen,rs=leer(pg,11,cen0=ult)
    if cen is None: print("sin centros",pg); continue
    ult=cen; rows+=rs
print("filas:",len(rows))
recs=[]
for r in rows:
    c=r["cand"]; cod=uniq(c[0])[0] if c[0] else None
    rec=dict(page=r["page"],y=r["y"],cod=cod,ok=False)
    G=uniq(c[6])[:3]; H=uniq(c[7])[:3]; I=uniq(c[8])[:3]; J=uniq(c[9])[:3]; K=uniq(c[10])[:3]
    for j,n in enumerate(C[1:],1): rec[n]=uniq(c[j])[0] if c[j] else None
    best=None
    for g,h,i,j,k in itertools.product(G or [None],H or [None],I or [None],J or [None],K or [None]):
        if None in (g,h,k): continue
        e1=abs(k-(h-g)); e2=abs(k-((i or 0)+(j or 0))) if (i is not None or j is not None) else 9e9
        sc=(e1<=3)+(e2<=3)
        if best is None or sc>best[0]: best=(sc,g,h,i,j,k)
    if best and best[0]>=1:
        rec.update(insumos=best[1],prod=best[2],rem_trab=best[3],rem_cap=best[4],va=best[5],ok=True,doble=best[0]==2)
    recs.append(rec)
D=pd.DataFrame(recs); D["ncols"]=D[C[1:]].notna().sum(axis=1); D=D[D.ncols>=5].sort_values(["page","y"]).reset_index(drop=True)
D.to_csv("c2c_filas_todas.csv",index=False); print("filas con datos:",len(D),"| verificadas:",int(D.ok.sum()),"| sin código:",int(D.cod.isna().sum()))
