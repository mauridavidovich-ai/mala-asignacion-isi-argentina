# Replica en Python del paso 4 (codigo/04_proteccion_y_brechas.R): mismas muestras, mismas formulas, errores HC1.
import sys, re, csv, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
biica, p124, out = sys.argv[1], sys.argv[2], sys.argv[3]
CONC = {
"15A":[201],"15B":[204],"15C":[203],"15D":[312],"15E":[202],"15F":[205],"15G":[206],"15H":[207],"15I":[208],
"15J":[209],"15K":[209],"15L":[211],"15M":[212],"15N":[213],"15O":[209,214],
"16A":[220],"17A":[231],"17B":[232,233,239,244],"18A":[243],"19A":[241],"19B":[291,292,293,299],
"20A":[251],"20B":[251],"20C":[252],"20D":[259],"21A":[271],"21B":[272],"21C":[279],
"22A":[280],"22B":[280],"22C":[280],"23A":[321],
"24A":[319],"24B":[319],"24C":[313],"24D":[311,319],"24E":[319],"24F":[311],
"25A":[300],"25B":[309],"25C":[399],
"26A":[332],"26B":[331,333],"26C":[334],"26D":[339],"26E":[339],"26F":[339],
"27A":[341,342],"28A":[350],"28B":[350],"28C":[350],"28D":[350],
"29A":[360],"29B":[360],"29C":[360],"29D":[369],"30A":[369],
"31A":[370],"31B":[370],"31C":[379],"31D":[379],"31E":[379],"32A":[370,379],
"33A":[391],"33B":[391,393],"33C":[392],
"34A":[383],"34B":[383],"35A":[381],"35B":[382],"35C":[386],"35D":[385],"35E":[389],"35F":[389],
"36A":[260],"36B":[260],"36C":[260],"36D":[260],"36E":[394,395,399],
}
t59={}
for l in open(p124,encoding="utf-8",errors="ignore"):
    n=l.replace(",",".").split()
    if len(n)>=4 and re.fullmatch(r"\d{3}",n[0]):
        for k in range(0,len(n)-3,4):
            if re.fullmatch(r"\d{3}",n[k]): t59[int(n[k])]=dict(cost=float(n[k+1]),comE=float(n[k+2]),comD=float(n[k+3]))
print("Tabla 5.9, sectores:",len(t59))
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def tab(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy()
    b["clave"]=b["div"].astype(int).astype(str)+b.letra.str.strip()
    for y in yrs: b[y]=pd.to_numeric(b[y],errors="coerce")
    return b.set_index("clave")
EST,E,V=tab(1),tab(2),tab(3)
assert set(E.index)==set(CONC) and list(E.index)==list(V.index)==list(EST.index), set(E.index)^set(CONC)
prot=np.array([np.mean([t59[c]["comD"] for c in CONC[k]])-1 for k in E.index])
nombre=E.nombre.str.strip(); excl=(nombre.str.contains("REFINACI")|nombre.str.contains("TABACO")).values
def mco(y,X):
    X=np.column_stack([np.ones(len(y)),X]); n,k=X.shape; pan=np.linalg.inv(X.T@X); b=pan@X.T@y; e=y-X@b
    ee=np.sqrt(np.diag(pan@(X.T@(X*e[:,None]**2))@pan)*n/(n-k)); r2=1-(e**2).sum()/((y-y.mean())**2).sum()
    return b,ee,r2,n
F=[]
for a in [1953,1963,1973,1984,1993]:
    s=(V[a]/V[a].sum()).values; l=(E[a]/E[a].sum()).values
    y=np.log(s/l); tam=np.log((E[a]/EST[a]).values)
    ok=~excl&np.isfinite(y)&np.isfinite(tam)
    b1,e1,r1,n=mco(y[ok],prot[ok]); b2,e2,r2,_=mco(y[ok],np.column_stack([prot[ok],tam[ok]]))
    F.append(dict(censo=a,ramas=n,coef_proteccion=b1[1],ee=e1[1],R2=r1,coef_proteccion_con_tamanio=b2[1],ee2=e2[1],coef_tamanio=b2[2],ee3=e2[2],R2_b=r2,
                  t_tamanio=b2[2]/e2[2]))
T=pd.DataFrame(F); pd.set_option("display.width",250)
print(T.round(4).to_string(index=False))
T.drop(columns="t_tamanio").round(3).to_csv(out+"/tabla8_regresion_proteccion.csv",index=False)
with open("datos/balassa1982_tabla5_9.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["sector_ciiu_rev1","tipo_cambio_costo","tipo_cambio_mercancia_exportacion","tipo_cambio_mercancia_mercado_interno"])
    for c in sorted(t59): w.writerow([c,t59[c]["cost"],t59[c]["comE"],t59[c]["comD"]])
with open("datos/concordancia_biica_balassa.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["rama_biica","sectores_balassa"])
    for k,v in CONC.items(): w.writerow([k," ".join(map(str,v))])
