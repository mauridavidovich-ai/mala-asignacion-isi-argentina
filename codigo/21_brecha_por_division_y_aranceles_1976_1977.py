# La brecha por tamanio y la apertura de 1976-1981.
# A. Brecha por tamanio dentro de cada division (CIIU Rev. 2, 9 divisiones) en 1973 y 1984, y su cambio contra la proteccion.
# B. Cambio de cada rama de la BIICA entre censos contra la rebaja de aranceles legales de 1976-1977 (Nogues, 1986, tabla 6).
# Fuentes: CNE 1974 (cuadros 2 c y 3 e) y CNE 1985 (cuadro 6), transcriptos; BIICA; NBER-CES (participacion del salario de EE.UU.);
#          Balassa (1982), tabla 5.9 (proteccion nominal de 1969); Nogues (1986), World Bank Staff Working Paper 765, tabla 6.
# Uso: python brecha_por_division_y_aranceles.py cne1974.csv cne1985.csv BIICA.xlsx nberces.csv balassa_tabla5_9.csv concordancia_biica_balassa.csv salida
import sys, itertools, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
f74, f85, biica, nber, t59_csv, conc_csv, out = sys.argv[1:8]
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)

# ---------- Nogues (1986), tabla 6: aranceles legales (%) de octubre de 1976 y diciembre de 1977, y proteccion realizada de febrero de 1977
NOG = {321:("Textiles",107.7,57.4,41.1), 322:("Confecciones",200.0,95.0,79.2), 341:("Papel",28.9,29.0,30.8), 351:("Quimicos industriales",75.6,35.2,36.6),
       352:("Otros quimicos",98.8,17.0,0.0), 355:("Caucho",110.0,45.0,29.6), 362:("Vidrio",94.3,41.8,12.3), 369:("Otros minerales no metalicos",66.0,11.0,0.0),
       371:("Hierro y acero",88.8,48.2,60.7), 372:("Metales no ferrosos",68.5,44.5,47.0), 381:("Productos metalicos",132.9,45.9,10.0),
       382:("Maquinaria no electrica",98.3,65.5,19.7), 383:("Maquinaria electrica",89.1,61.3,55.7), 384:("Equipo de transporte",127.0,87.2,29.7),
       385:("Instrumentos",80.0,50.0,73.3)}
nog = pd.DataFrame(NOG, index=["industria","arancel_oct_1976","arancel_dic_1977","proteccion_realizada_feb_1977"]).T
nog[["arancel_oct_1976","arancel_dic_1977","proteccion_realizada_feb_1977"]] = nog[["arancel_oct_1976","arancel_dic_1977","proteccion_realizada_feb_1977"]].astype(float)
nog["rebaja"] = np.log(1+nog.arancel_oct_1976/100)-np.log(1+nog.arancel_dic_1977/100)      # caida de log(1+arancel)
nog.index.name = "ciiu_rev2"
print("Nogues (1986), tabla 6. Promedio simple de las 15 industrias:", nog[["arancel_oct_1976","arancel_dic_1977"]].mean().round(1).to_dict(), "(el impreso, ponderado: 93,7 y 52,7)")

# ---------- BIICA por rama
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def tab(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy()
    b["div"]=b["div"].astype(int); b["letra"]=b.letra.str.strip(); b["clave"]=b["div"].astype(str)+b.letra
    for y in yrs: b[y]=pd.to_numeric(b[y],errors="coerce")
    return b.set_index("clave")
EST,OCU,VA=tab(1),tab(2),tab(3)
conc=pd.read_csv(conc_csv).set_index("rama_biica").sectores_balassa; t59=pd.read_csv(t59_csv).set_index("sector_ciiu_rev1").tipo_cambio_mercancia_mercado_interno
prot69=pd.Series({k:np.mean([t59[int(c)] for c in conc[k].split()])-1 for k in OCU.index})
def div2(d,l):      # division de la BIICA (CIIU Rev. 3) -> division CIIU Rev. 2
    if d in (15,16): return 31
    if d in (17,18,19): return 32
    if d==20: return 33
    if d in (21,22): return 34
    if d in (23,24,25): return 35
    if d==26: return 36
    if d==27: return 37
    if d==36: return 38 if l=="B" else (39 if l=="E" else 33)
    return 38
# rama de la BIICA -> industria de la tabla de Nogues (CIIU Rev. 2, tres digitos). Asignacion propia.
R3={"17A":[321],"17B":[321],"18A":[322],"21A":[341],"21B":[341],"21C":[341],"24D":[351],"24F":[351],"24A":[352],"24B":[352],"24C":[352],"24E":[352],
    "25A":[355],"25B":[355],"26A":[362],"26B":[369],"26C":[369],"26D":[369],"26E":[369],"26F":[369],"27A":[371,372],
    "28A":[381],"28B":[381],"28C":[381],"28D":[381],"36B":[381],"29A":[382],"29B":[382],"29C":[382],"29D":[382],"30A":[382],
    "31A":[383],"31B":[383],"31C":[383],"31D":[383],"31E":[383],"32A":[383],"34A":[384],"34B":[384],"35A":[384],"35B":[384],"35C":[384],"35D":[384],"35E":[384],"35F":[384],
    "33A":[385],"33B":[385],"33C":[385]}
B=pd.DataFrame({"nombre":OCU.nombre.str.strip(),"div":OCU["div"],"letra":OCU.letra,"prot69":prot69})
B["div2"]=[div2(d,l) for d,l in zip(B["div"],B.letra)]
for v in ("arancel_oct_1976","arancel_dic_1977","proteccion_realizada_feb_1977","rebaja"):
    B[v]=[np.mean([nog.loc[c,v] for c in R3[k]]) if k in R3 else np.nan for k in B.index]
B["industria"]=[ "-".join(map(str,R3[k])) if k in R3 else None for k in B.index]

# =====================================================================================================================
# A. Brecha por tamanio dentro de cada division, 1973 y 1984
# =====================================================================================================================
a=pd.read_csv(f74); a["va"]=a.valor_agregado_neto_impuestos_internos+a.impuestos_internos
a=a.rename(columns={"clase":"t","personal_total":"l","establecimientos":"e"})[["division","t","e","l","va"]]
b=pd.read_csv(f85); tot85=b[b.escala==0].set_index("division"); b=b[b.escala>0].rename(columns={"escala":"t","personal_total":"l","establecimientos":"e","valor_agregado_censal":"va"})[["division","t","e","l","va"]]
s85=b.groupby("division")[["e","l","va"]].sum()
print(f"\nControles. 1973: personal {int(a.l.sum())} (nota del proyecto: 1.525.257). 1984: diferencia maxima entre la suma de tamanios y el total de la division: "
      f"establecimientos {int((s85.e-tot85.establecimientos).abs().max())}, personal {int((s85.l-tot85.personal_total).abs().max())}, valor agregado {int((s85.va-tot85.valor_agregado_censal).abs().max())}")
n=pd.read_csv(nber); n=n[(n.year>=1958)&(n.year<=1993)]
sic2={20:31,21:31,22:32,23:32,31:32,24:33,25:33,26:34,27:34,28:35,29:35,30:35,32:36,33:37,34:38,35:38,36:38,37:38,38:38,39:39}
n["div2"]=(n.sic//100).map(sic2); us=n.groupby("div2")[["pay","vadd"]].sum(); beta=1.5*us.pay/us.vadd
SIG=3.0; RHO=(SIG-1)/SIG
def gan(w,l,bt):            # ganancia de igualar el producto marginal del trabajo entre grupos, con el capital fijo
    w=w/w.sum(); l=l/l.sum(); c=w/l**(bt*RHO); ls=c**(1/(1-bt*RHO)); ls=ls/ls.sum(); return (c*ls**(bt*RHO)).sum()**(1/RHO)-1
F=[]
for anio,d in ((1973,a),(1984,b)):
    for v,x in d.groupby("division"):
        x=x.sort_values("t"); w=(x.va/x.va.sum()).values; l=(x.l/x.l.sum()).values; r=w/l; tam=(x.l/x.e).values
        X=np.column_stack([np.ones(5),np.log(tam)]); W=np.diag(l); pend=np.linalg.solve(X.T@W@X,X.T@W@np.log(r))[1]
        ch=x[x.t<=2]; gr=x[x.t==5]
        F.append(dict(anio=anio,division=v,ganancia=gan(w.copy(),l.copy(),beta[v]),pendiente=pend,
                      brecha_grande_chico=np.log((gr.va.sum()/gr.l.sum())/(ch.va.sum()/ch.l.sum())),
                      va_rel_hasta5=r[0],va_rel_mas100=r[4],empleo_hasta10=l[:2].sum(),empleo_mas100=l[4],va=x.va.sum(),l=x.l.sum()))
G=pd.DataFrame(F)
for anio in (1973,1984):
    g=G[G.anio==anio]; pe=g.va/g.va.sum(); print(f"{anio}: ganancia dentro de las divisiones, agregada {100*(np.exp((pe*np.log(1+g.ganancia)).sum())-1):.1f} % (paper: 5,7 % en 1973 y 10,7 % en 1984)")
P=G.pivot(index="division",columns="anio",values=["ganancia","pendiente","brecha_grande_chico","empleo_hasta10"])
D=pd.DataFrame({"ganancia_1973":100*P["ganancia"][1973],"ganancia_1984":100*P["ganancia"][1984],
                "pendiente_1973":P["pendiente"][1973],"pendiente_1984":P["pendiente"][1984],
                "brecha_1973":P["brecha_grande_chico"][1973],"brecha_1984":P["brecha_grande_chico"][1984],
                "empleo_hasta10_1973":100*P["empleo_hasta10"][1973],"empleo_hasta10_1984":100*P["empleo_hasta10"][1984]})
D["d_ganancia"]=D.ganancia_1984-D.ganancia_1973; D["d_pendiente"]=D.pendiente_1984-D.pendiente_1973; D["d_brecha"]=D.brecha_1984-D.brecha_1973
D["d_empleo_hasta10"]=D.empleo_hasta10_1984-D.empleo_hasta10_1973
pes=OCU[1973].fillna(0)
agg=lambda col: B.assign(p=pes).dropna(subset=[col]).groupby("div2").apply(lambda x: np.average(x[col],weights=x.p) if x.p.sum()>0 else np.nan)
D["prot69"]=agg("prot69"); D["arancel_1976"]=agg("arancel_oct_1976"); D["arancel_1977"]=agg("arancel_dic_1977"); D["rebaja_1976_77"]=agg("rebaja")
D["cobertura_arancel"]=B.assign(p=pes).groupby("div2").apply(lambda x: x.p[x.rebaja.notna()].sum()/x.p.sum())
NOMB={31:"Alimentos, bebidas y tabaco",32:"Textiles, confecciones y cuero",33:"Madera y muebles",34:"Papel e imprenta",35:"Quimicos, petroleo, caucho",36:"Minerales no metalicos",37:"Metalicas basicas",38:"Productos metalicos, maquinaria y equipo",39:"Otras"}
D.insert(0,"nombre",pd.Series(NOMB))
print("\nA. Brecha por tamanio dentro de cada division (ganancia en % del producto de la division; pendiente = elasticidad del valor agregado por ocupado al tamanio)")
print(D[["nombre","ganancia_1973","ganancia_1984","d_ganancia","pendiente_1973","pendiente_1984","d_pendiente","brecha_1973","brecha_1984","d_brecha","prot69","arancel_1976","arancel_1977","cobertura_arancel"]].round(2).to_string())
def rangos(x,y):            # correlacion de rangos con valor p exacto (todas las permutaciones)
    ok=x.notna()&y.notna(); xr=x[ok].rank().values; yr=y[ok].rank().values; m=len(xr); r=np.corrcoef(xr,yr)[0,1]
    Pm=np.array(list(itertools.permutations(yr))); xz=(xr-xr.mean())/xr.std(); rs=((Pm-Pm.mean(1,keepdims=True))/Pm.std(1,keepdims=True))@xz/m
    return r,float(np.mean(np.abs(rs)>=abs(r)-1e-12)),m
K=[]
print("\nCorrelacion de rangos entre divisiones (p exacto por permutacion)")
for x,ex in (("prot69","proteccion nominal de 1969"),("rebaja_1976_77","rebaja de aranceles 1976-77")):
    for y,ey in (("d_ganancia","cambio de la ganancia 1973-84"),("d_pendiente","cambio de la pendiente 1973-84"),("d_brecha","cambio de la brecha grande/chico 1973-84"),("d_empleo_hasta10","cambio del empleo en establecimientos de hasta 10"),("ganancia_1973","nivel de la ganancia en 1973")):
        r,p,m=rangos(D[x],D[y]); K.append(dict(exposicion=ex,variable=ey,correlacion_de_rangos=r,p=p,divisiones=m)); print(f"  {ex} | {ey}: {r:.2f} (p = {p:.2f}, n = {m})")

# =====================================================================================================================
# B. Cambios por rama entre censos y rebaja de aranceles de 1976-1977
# =====================================================================================================================
def mco_cl(y,X,g):
    n_,k=X.shape; pan=np.linalg.inv(X.T@X); bb=pan@X.T@y; u=y-X@bb; gs=np.unique(g); Gn=len(gs)
    meat=sum(np.outer(X[g==c].T@u[g==c],X[g==c].T@u[g==c]) for c in gs)
    return bb,np.sqrt(np.diag(pan@meat@pan*(Gn/(Gn-1))*((n_-1)/(n_-k)))),Gn
def wild_p(y,X,g,j):        # prueba de signos por grupo con la hipotesis nula impuesta; recorre las 2^G combinaciones
    bb,ee,Gn=mco_cl(y,X,g); t0=bb[j]/ee[j]; Xr=np.delete(X,j,axis=1); fr=Xr@np.linalg.lstsq(Xr,y,rcond=None)[0]; ur=y-fr
    gs=np.unique(g); idx=np.searchsorted(gs,g); n_,k=X.shape; pan=np.linalg.inv(X.T@X)
    W=np.array(list(itertools.product([-1.0,1.0],repeat=Gn))); Y=fr[None,:]+ur[None,:]*W[:,idx]; Bs=Y@X@pan; U=Y-Bs@X.T; meat=np.zeros((len(W),k,k))
    for c in range(Gn):
        s=U[:,idx==c]@X[idx==c]; meat+=s[:,:,None]*s[:,None,:]
    V=np.einsum("ab,rbc,cd->rad",pan,meat,pan)*(Gn/(Gn-1))*((n_-1)/(n_-k)); return float(np.mean(np.abs(Bs[:,j]/np.sqrt(V[:,j,j]))>=abs(t0)-1e-9))
def rel(y): s=VA[y]/VA[y].sum(); l=OCU[y]/OCU[y].sum(); return np.log(s/l)
for y0,y1 in ((1963,1973),(1973,1984),(1984,1993),(1973,1993)):
    ok=(EST[y0]>0)&(EST[y1]>0)&(OCU[y0]>0)&(OCU[y1]>0)
    B[f"d_estab_{y0}_{y1}"]=np.where(ok,np.log(EST[y1]/EST[y0].where(ok)),np.nan); B[f"d_ocup_{y0}_{y1}"]=np.where(ok,np.log(OCU[y1]/OCU[y0].where(ok)),np.nan)
    B[f"d_tam_{y0}_{y1}"]=B[f"d_ocup_{y0}_{y1}"]-B[f"d_estab_{y0}_{y1}"]; B[f"d_varel_{y0}_{y1}"]=np.where(ok&(VA[y0]>0)&(VA[y1]>0),rel(y1)-rel(y0),np.nan)
M=B[B.rebaja.notna()].copy()
print(f"\nB. Ramas de la BIICA con arancel en la tabla de Nogues: {len(M)} en {M.industria.nunique()} industrias")
print(M[["nombre","industria","arancel_oct_1976","arancel_dic_1977","rebaja","prot69","d_estab_1973_1984","d_ocup_1973_1984","d_tam_1973_1984","d_varel_1973_1984"]].round(2).to_string())
Fr=[]
for x,ex in (("rebaja","rebaja de aranceles 1976-77 (log)"),("prot69","proteccion nominal de 1969")):
    for per in ("1963_1973","1973_1984","1984_1993","1973_1993"):
        fila=dict(exposicion=ex,periodo=per.replace("_","-"))
        for v,ev in (("d_estab","establecimientos"),("d_ocup","ocupados"),("d_tam","ocupados_por_establecimiento"),("d_varel","valor_agregado_por_ocupado_relativo")):
            s=M.dropna(subset=[f"{v}_{per}",x]); y=s[f"{v}_{per}"].values; X=np.column_stack([np.ones(len(s)),s[x].values]); g=s.industria.values
            bb,ee,Gn=mco_cl(y,X,g); fila["ramas"]=len(s); fila["industrias"]=Gn; fila[f"coef_{ev}"]=bb[1]; fila[f"ee_{ev}"]=ee[1]; fila[f"p_{ev}"]=wild_p(y,X,g,1)
        Fr.append(fila)
T=pd.DataFrame(Fr)
print("\nCoeficiente de la exposicion en el cambio de cada rama entre censos (diferencia de logaritmos). ee agrupados por industria; p por prueba de signos por industria")
for ev in ("establecimientos","ocupados","ocupados_por_establecimiento","valor_agregado_por_ocupado_relativo"):
    print(f"\n  {ev}"); print(T[["exposicion","periodo","ramas","industrias",f"coef_{ev}",f"ee_{ev}",f"p_{ev}"]].round(3).to_string(index=False))
I=M.groupby("industria").agg(arancel_1976=("arancel_oct_1976","first"),arancel_1977=("arancel_dic_1977","first"),rebaja=("rebaja","first"),ramas=("rebaja","size"))
for y in (1963,1973,1984,1993): I[f"e{y}"]=EST[y].reindex(M.index).groupby(M.industria).sum(); I[f"l{y}"]=OCU[y].reindex(M.index).groupby(M.industria).sum()
for y0,y1 in ((1963,1973),(1973,1984),(1984,1993)):
    I[f"d_estab_{y0}_{y1}"]=np.log(I[f"e{y1}"]/I[f"e{y0}"]); I[f"d_tam_{y0}_{y1}"]=np.log(I[f"l{y1}"]/I[f"e{y1}"])-np.log(I[f"l{y0}"]/I[f"e{y0}"])
print("\nPor industria de la tabla de Nogues"); print(I[["ramas","arancel_1976","arancel_1977","rebaja","d_estab_1973_1984","d_tam_1973_1984","d_tam_1963_1973","d_tam_1984_1993"]].round(2).to_string())
print("\nCorrelacion de rangos entre industrias con la rebaja de 1976-77 (p por permutacion, 20.000 sorteos, semilla 20261205)")
rng=np.random.default_rng(20261205)
def rangos_mc(x,y):
    xr=x.rank().values; yr=y.rank().values; m=len(xr); r=np.corrcoef(xr,yr)[0,1]; Pm=np.array([rng.permutation(yr) for _ in range(20000)])
    xz=(xr-xr.mean())/xr.std(); return r,float(np.mean(np.abs(((Pm-Pm.mean(1,keepdims=True))/Pm.std(1,keepdims=True))@xz/m)>=abs(r)-1e-12)),m
for y,ey in (("d_tam_1963_1973","tamanio medio 1963-73 (antes)"),("d_tam_1973_1984","tamanio medio 1973-84"),("d_tam_1984_1993","tamanio medio 1984-93"),("d_estab_1973_1984","establecimientos 1973-84")):
    r,p,m=rangos_mc(I.rebaja,I[y]); K.append(dict(exposicion="rebaja de aranceles 1976-77, por industria",variable=ey,correlacion_de_rangos=r,p=p,divisiones=m)); print(f"  {ey}: {r:.2f} (p = {p:.2f}, n = {m})")

nog.round(4).to_csv(f"{out}/nogues1986_tabla6_aranceles_1976_1977.csv")
D.round(4).to_csv(f"{out}/brecha_por_tamanio_por_division_1973_1984.csv",index_label="division_ciiu_rev2")
M.drop(columns=["div","letra"]).round(4).to_csv(f"{out}/ramas_biica_y_aranceles_1976_1977.csv",index_label="rama_biica")
T.round(4).to_csv(f"{out}/regresiones_cambios_por_rama_y_rebaja_de_aranceles.csv",index=False)
pd.DataFrame(K).round(3).to_csv(f"{out}/correlaciones_brecha_por_division_y_exposicion.csv",index=False)
