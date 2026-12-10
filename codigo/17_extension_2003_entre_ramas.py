# Extiende a 2003 las medidas entre ramas (BIICA): dispersion, ganancia entre divisiones y regresion con proteccion y tamanio.
import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
biica, nber, conc_csv, t59_csv = sys.argv[1:5]
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def leer(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True)
    for y in yrs: d[y]=pd.to_numeric(d[y],errors="coerce")
    return d
def ramas(n):
    d=leer(n); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy()
    b["clave"]=b["div"].astype(int).astype(str)+b.letra.str.strip(); return b.set_index("clave")
def divisiones(n):
    d=leer(n); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[1]+1:(t[2]-1 if len(t)>2 else None)].copy(); b["div"]=b["div"].astype(int); return b.set_index("div")
EST,E,V=ramas(1),ramas(2),ramas(3)
nombre=E.nombre.str.strip(); excl=(nombre.str.contains("REFINACI")|nombre.str.contains("TABACO")).values
conc=pd.read_csv(conc_csv).set_index("rama_biica").sectores_balassa; t59=pd.read_csv(t59_csv).set_index("sector_ciiu_rev1").tipo_cambio_mercancia_mercado_interno
prot=np.array([np.mean([t59[int(c)] for c in conc[k].split()])-1 for k in E.index])
def mco(y,X):
    X=np.column_stack([np.ones(len(y)),X]); n,k=X.shape; pan=np.linalg.inv(X.T@X); b=pan@X.T@y; e=y-X@b
    return b,np.sqrt(np.diag(pan@(X.T@(X*e[:,None]**2))@pan)*n/(n-k)),1-(e**2).sum()/((y-y.mean())**2).sum(),n
print("A. Entre 79 ramas, sin petroleo ni tabaco")
for a in [1953,1963,1973,1984,1993,2003]:
    s=V[a].values.copy(); l=E[a].values.astype(float).copy(); ok=~excl&np.isfinite(s)&np.isfinite(l)&(s>0)&(l>0)
    w=s[ok]/s[ok].sum(); p=l[ok]/l[ok].sum(); r=np.log(w/p); sd=np.sqrt((p*(r-(p*r).sum())**2).sum())
    s2=(V[a]/V[a].sum()).values; l2=(E[a]/E[a].sum()).values; y=np.log(s2/l2); tam=np.log((E[a]/EST[a]).values); k=~excl&np.isfinite(y)&np.isfinite(tam)
    b1,e1,r1,n=mco(y[k],prot[k]); b2,e2,r2,_=mco(y[k],np.column_stack([prot[k],tam[k]]))
    print(f"{a}: ramas {ok.sum()} desvio {sd:.3f} | prot sola {b1[1]:.3f} ({e1[1]:.3f}) | con tamanio: prot {b2[1]:.3f} ({e2[1]:.3f}) tam {b2[2]:.3f} ({e2[2]:.3f}) R2 {r2:.2f} n={n}")
print("\nB. Total de la industria")
tot=lambda n: leer(n)[lambda d: d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"].iloc[0]
te,to=tot(1),tot(2)
for a in [1973,1984,1993,2003]: print(a,"establecimientos",int(te[a]),"ocupados",int(to[a]),"ocupados por establecimiento",round(to[a]/te[a],1))
print("\nC. Entre 20 divisiones (sin 16 ni 23), participacion del salario de EE.UU. x 1,5")
n=pd.read_csv(nber); n=n[(n.year>=1958)&(n.year<=1993)]
def ciiu(sic):
    a=sic//100; b=sic//10
    m={20:15,21:16,22:17,23:18,31:19,24:20,26:21,27:22,29:23,28:24,30:25,32:26,33:27,34:28,38:33,25:36,39:36}
    if a in m: return m[a]
    if a==35: return 30 if b==357 else 29
    if a==36: return 29 if b==363 else (32 if b in (365,366,367) else 31)
    if a==37: return 34 if b==371 else 35
n["div"]=n.sic.map(ciiu); us=n.groupby("div")[["pay","vadd"]].sum(); beta=1.5*us.pay/us.vadd
DE,DV=divisiones(2),divisiones(3)
for a in [1953,1963,1973,1984,1993,2003]:
    idx=[d for d in DV.index if d not in (16,23) and np.isfinite(DV[a][d]) and np.isfinite(DE[a][d]) and DV[a][d]>0 and DE[a][d]>0]
    s=DV[a][idx].values; l=DE[a][idx].values.astype(float); bb=beta.reindex(idx).values; s=s/s.sum(); l=l/l.sum()
    br=np.log(s/l); aj=br+np.log(bb); dv=lambda x: np.sqrt((l*(x-(l*x).sum())**2).sum())
    lo=s*bb/(s*bb).sum(); g=100*(np.exp((s*bb*np.log(lo/l)).sum())-1)
    print(f"{a}: divisiones {len(idx)} desvio bruto {dv(br):.3f} corregido {dv(aj):.3f} ganancia {g:.1f} %")
