# Sensibilidad del resultado de 1973: la fuerza motriz por ocupado no sube con el tamanio dentro de la rama.
# Datos: CNE 1974, cuadro 1 l), filas controladas (cne1974_cuadro1l_escalas_controladas.csv).
# Uso: python sensibilidad_fuerza_motriz_1973.py cne1974_cuadro1l_escalas_controladas.csv
import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
e=pd.read_csv(sys.argv[1])
v=e[e.verificada&(e.valor_agregado>0)&(e.personal_total>0)&(e.fuerza_motriz_hp>0)].copy(); v=v[~(v.rama_ciiu_rev2//10).isin([3530,3140])]
v["ly"]=np.log(v.valor_agregado/v.personal_total); v["ls"]=np.log(v.personal_total/v.establecimientos); v["lk"]=np.log(v.fuerza_motriz_hp/v.personal_total)
def fe(d,dep,xs,g,pond=True):
    s=d.copy(); s=s[s.groupby(g)[dep].transform("size")>=2]; w=s.personal_total.values.astype(float) if pond else np.ones(len(s))
    dm=lambda c: (s[c].values-pd.Series(s[c].values*w).groupby(s[g].values).transform("sum").values/pd.Series(w).groupby(s[g].values).transform("sum").values)*np.sqrt(w)
    y=dm(dep); X=np.column_stack([dm(x) for x in xs]); pan=np.linalg.inv(X.T@X); b=pan@X.T@y; u=y-X@b; gg=s[g].values
    meat=sum(np.outer(X[gg==c].T@u[gg==c],X[gg==c].T@u[gg==c]) for c in np.unique(gg)); G=len(np.unique(gg)); n=len(s); k=X.shape[1]+G
    return b,np.sqrt(np.diag(pan@meat@pan)*(G/(G-1))*((n-1)/(n-k))),n,G
def linea(et,d,g="rama_ciiu_rev2",pond=True):
    a,ea,n,G=fe(d,"ly",["ls"],g,pond); k,ek,_,_=fe(d,"lk",["ls"],g,pond); c,ec,_,_=fe(d,"ly",["ls","lk"],g,pond)
    print(f"{et}: VA/L {a[0]:.3f} ({ea[0]:.3f}) | HP/L {k[0]:.3f} ({ek[0]:.3f}) | VA/L con HP/L {c[0]:.3f} ({ec[0]:.3f}), coef. HP/L {c[1]:.3f} ({ec[1]:.3f}) | filas {n}, grupos {G}")
print("Elasticidad al tamanio dentro de la rama, 1973. Sensibilidad")
linea("base, ponderado por personal",v); linea("sin ponderar",v,pond=False); linea("sin los establecimientos de 1 ocupado",v[v.codigo_escala>=3])
linea("solo hasta 100 ocupados",v[v.codigo_escala<=10]); linea("solo mas de 50 ocupados",v[v.codigo_escala>=9])
v["div"]=v.rama_ciiu_rev2//1000; v["r3"]=v.rama_ciiu_rev2//100; v["r4"]=v.rama_ciiu_rev2//10
for niv in ("r4","r3","div"): linea(f"efectos fijos de {niv} en vez de rama a 5 digitos",v,g=niv)
v["t5"]=np.select([v.codigo_escala<=3,v.codigo_escala==4,v.codigo_escala<=8,v.codigo_escala<=10],[1,2,3,4],5)
a=v.groupby(["div","t5"])[["establecimientos","fuerza_motriz_hp","personal_total","valor_agregado"]].sum().reset_index()
a["ly"]=np.log(a.valor_agregado/a.personal_total); a["ls"]=np.log(a.personal_total/a.establecimientos); a["lk"]=np.log(a.fuerza_motriz_hp/a.personal_total); linea("1973, division x 5 tamanios (filas controladas)",a,g="div")
t=v.groupby("t5")[["fuerza_motriz_hp","personal_total","valor_agregado"]].sum(); tot=t.sum()
print("Toda la industria, filas controladas. HP por ocupado relativo por tamanio:",((t.fuerza_motriz_hp/t.personal_total)/(tot.fuerza_motriz_hp/tot.personal_total)).round(2).tolist(),
      "| VA por ocupado relativo:",((t.valor_agregado/t.personal_total)/(tot.valor_agregado/tot.personal_total)).round(2).tolist())
def cg(g,col):
    x=g[g.codigo_escala<=4]; y=g[g.codigo_escala>=11]
    return np.nan if len(x)==0 or len(y)==0 else np.log((y[col].sum()/y.personal_total.sum())/(x[col].sum()/x.personal_total.sum()))
B=pd.DataFrame({"va":v.groupby("rama_ciiu_rev2").apply(lambda g: cg(g,"valor_agregado")),"hp":v.groupby("rama_ciiu_rev2").apply(lambda g: cg(g,"fuerza_motriz_hp"))}).dropna()
print(f"Ramas con los dos extremos: {len(B)}. Mediana del log(mas de 100 / hasta 10): VA por ocupado {B.va.median():.2f}; HP por ocupado {B.hp.median():.2f}; con mas HP por ocupado en los grandes: {100*(B.hp>0).mean():.0f} %; correlacion entre las dos brechas {B.va.corr(B.hp):.2f}")
