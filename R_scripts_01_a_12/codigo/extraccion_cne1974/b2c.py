import pandas as pd, numpy as np
AG=[311,312,313,314,321,322,323,324,331,332,341,342,351,352,353,354,355,356,361,362,369,371,372,381,382,383,384,385,390]
D=pd.read_csv("c2c_filas_todas.csv")
# 1) cortar en bloques: la fila de total de la escala es la que tiene código 1..16 creciente
blo=[]; cur=[]; esc=0
for _,r in D.iterrows():
    c=r.cod
    if pd.notna(c) and 1<=c<=16 and c==esc+1: esc=int(c); blo.append((esc,r,cur)); cur=[]
    else: cur.append(r)
print("escalas:",[b[0] for b in blo],"| filas tras el último total:",len(cur))
out=[]; resumen=[]
for esc,tot,rs in blo:
    # 2) códigos de agrupación: aceptar los leídos si respetan el orden; completar huecos de un solo elemento
    cods=[int(r.cod) if (pd.notna(r.cod) and int(r.cod) in AG) else None for r in rs]
    last=-1; fijo=[]
    for c in cods:
        if c is not None and AG.index(c)>last: fijo.append(c); last=AG.index(c)
        else: fijo.append(None)
    for i,c in enumerate(fijo):
        if c is None:
            a=AG.index(fijo[i-1]) if i>0 and fijo[i-1] else -1
            nxt=[AG.index(x) for x in fijo[i+1:] if x]; b=nxt[0] if nxt else len(AG)
            libres=AG[a+1:b]
            if len(libres)==1: fijo[i]=libres[0]
            elif libres and len({x//10 for x in libres})==1: fijo[i]=-(libres[0]//10)     # agrupación incierta, división segura
    for r,c in zip(rs,fijo):
        out.append(dict(escala=esc,agrup=c,division=(None if c is None else (abs(c)//10 if c>0 else -c)),va=r.va,imp=r.imp,rem_trab=r.rem_trab,prod=r["prod"],ok=bool(r.ok)))
    s=np.nansum([r.va for r in rs]); dif=s-tot.va if pd.notna(tot.va) else np.nan
    resumen.append((esc,len(rs),sum(c is None for c in fijo),int(s),tot.va,dif))
    out.append(dict(escala=esc,agrup=0,division=0,va=tot.va,imp=tot.imp,rem_trab=tot.rem_trab,prod=tot["prod"],ok=bool(tot.ok)))
for x in resumen: print("  escala %2d: %2d filas, %d sin división | suma VA %11d | total %s | dif %s (%.2f%%)"%(x[0],x[1],x[2],x[3],x[4],x[5],100*x[5]/x[4] if x[4] else 0))
O=pd.DataFrame(out); O.to_csv("c2c_escala_agrup.csv",index=False)
