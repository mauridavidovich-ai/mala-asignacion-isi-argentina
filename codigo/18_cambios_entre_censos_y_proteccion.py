# Replica de la tabla 32 del paso 12: cambios entre censos por rama y proteccion nominal de 1969 (sin petroleo ni tabaco, errores HC1).
import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
biica, conc_csv, t59_csv = sys.argv[1:4]
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def ramas(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy()
    for y in yrs: b[y]=pd.to_numeric(b[y],errors="coerce")
    b["clave"]=b["div"].astype(int).astype(str)+b.letra.str.strip(); return b.set_index("clave")
EST,E=ramas(1),ramas(2)
excl=(E.nombre.str.contains("REFINACI")|E.nombre.str.contains("TABACO")).values
conc=pd.read_csv(conc_csv).set_index("rama_biica").sectores_balassa; t59=pd.read_csv(t59_csv).set_index("sector_ciiu_rev1").tipo_cambio_mercancia_mercado_interno
prot=np.array([np.mean([t59[int(c)] for c in conc[k].split()])-1 for k in E.index])
def una(y,x):
    k=~excl&np.isfinite(y)&np.isfinite(x); y=y[k]; X=np.column_stack([np.ones(k.sum()),x[k]]); n,p=X.shape
    pan=np.linalg.inv(X.T@X); b=pan@X.T@y; e=y-X@b; ee=np.sqrt(np.diag(pan@(X.T@(X*e[:,None]**2))@pan)*n/(n-p))
    return f"{b[1]:6.2f} ({ee[1]:.2f}) n={n}"
with np.errstate(all="ignore"):
    for p in [(1963,1973),(1973,1984),(1984,1993),(1973,1993),(1993,2003)]:
        dn=np.log((EST[p[1]]/EST[p[0]]).values.astype(float)); dl=np.log((E[p[1]]/E[p[0]]).values.astype(float))
        print(p,"establecimientos",una(dn,prot),"| ocupados",una(dl,prot),"| tamanio medio",una(dl-dn,prot))
