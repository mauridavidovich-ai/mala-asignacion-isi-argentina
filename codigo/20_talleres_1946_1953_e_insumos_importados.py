# Entrada de establecimientos 1946-1953 por rama y dependencia de insumos importados (matriz de insumo-producto de 1950).
# Matriz: CEPAL (1959), El desarrollo economico de la Argentina, vol. I, anexo I, cuadro apendice (pp. 106-107),
#         "Transacciones intersectoriales de bienes nacionales e importados en 1950", millones de m$n.
# Cierre de importaciones competidoras por grupo: CEPAL (1958), anexo IV (ver talleres.py).
# Establecimientos y ocupados por rama: BIICA (censos de 1935, 1946, 1954 con datos de 1953, y 1963).
# Uso: python talleres_insumos_importados.py BIICA.xlsx talleres_1946_1953_y_cierre_de_importaciones.csv carpeta_de_salida
import sys, itertools, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
biica, cierre_csv, out = sys.argv[1], sys.argv[2], sys.argv[3]

# --- 1. Matriz de 1950: columnas de los 15 sectores industriales (transcripcion de las pp. 106-107)
# sector: (numero, insumos nacionales, importaciones, insumos nacionales e importados, valor agregado, sueldos y salarios, otros ingresos, produccion)
M = {
 "alimentos":     (4, 11336.1, 235.1, 11571.3, 3100.9, 1754.5, 1346.4, 14672.2),
 "tabaco":        (5,   252.4,  41.0,   293.4,  566.3,   80.8,  485.5,   859.7),
 "textiles":      (6,  3925.8, 241.5,  4167.3, 2538.8, 1392.9, 1145.8,  6706.1),
 "confecciones":  (7,  2816.2, 289.6,  3105.8, 1170.3,  608.0,  562.2,  4276.1),
 "madera":        (8,  1211.4, 250.1,  1461.4,  816.6,  454.0,  362.6,  2278.0),
 "papel":         (9,  1075.0, 229.7,  1304.7, 1091.8,  507.0,  584.8,  2396.5),
 "quimicos":      (10, 1818.7, 153.3,  1972.0, 1297.1,  486.2,  810.9,  3269.2),
 "combustibles":  (11, 1234.7, 365.8,  1600.5,  806.9,  119.2,  687.7,  2407.4),
 "caucho":        (12,  255.6,  55.7,   311.3,  220.5,   90.8,  129.7,   531.8),
 "cuero":         (13, 1125.6,  11.6,  1137.2,  561.4,  331.0,  230.4,  1698.6),
 "piedras":       (14, 1062.7,  80.6,  1143.3,  999.0,  498.0,  501.0,  2142.3),
 "metales":       (15, 2049.1, 488.0,  2537.1, 1794.9,  848.3,  946.6,  4332.0),
 "vehiculos_maq": (16,  916.7, 195.2,  1112.0, 1403.7,  865.6,  538.0,  2515.7),
 "maq_electrica": (17,  675.1, 136.4,   811.5,  597.6,  277.5,  320.1,  1409.1),
 "otras":         (18,  347.9,  34.2,   382.2,  451.2,  200.2,  251.1,   833.4),
}
# coeficientes directos de importaciones intermedias impresos en el cuadro J (p. 97), para controlar la transcripcion
J = dict(alimentos=.016, tabaco=.048, textiles=.036, confecciones=.068, madera=.110, papel=.096, quimicos=.047, combustibles=.152,
         caucho=.105, cuero=.007, piedras=.038, metales=.113, vehiculos_maq=.078, maq_electrica=.097, otras=.041)
io = pd.DataFrame(M, index=["n","ins_nac","importaciones","ins_total","va","salarios","otros","produccion"]).T
c1 = (io.ins_nac+io.importaciones-io.ins_total).abs().max(); c2 = (io.salarios+io.otros-io.va).abs().max(); c3 = (io.ins_total+io.va-io.produccion).abs().max()
io["coef_insumo_importado"] = io.importaciones/io.produccion
io["imp_sobre_insumos"] = io.importaciones/io.ins_total
io["salarios_sobre_va"] = io.salarios/io.va
c4 = (io.coef_insumo_importado.round(3)-pd.Series(J)).abs().max()
print(f"Controles de la transcripcion: insumos {c1:.1f} | valor agregado {c2:.1f} | produccion {c3:.1f} (millones, redondeo) | diferencia maxima con el cuadro J {c4:.4f}")
print(io[["produccion","importaciones","coef_insumo_importado","imp_sobre_insumos","salarios_sobre_va"]].round(3).to_string())

# --- 2. Ramas de la BIICA
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def tab(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy()
    b["div"]=b["div"].astype(int); b["letra"]=b.letra.str.strip(); b["clave"]=b["div"].astype(str)+b.letra
    for y in yrs: b[y]=pd.to_numeric(b[y],errors="coerce")
    return b.set_index("clave")
E,L=tab(1),tab(2)
def sector(d,l):   # rama BIICA -> sector de la matriz de 1950
    if d==15: return "alimentos"
    if d==16: return "tabaco"
    if d==17: return "textiles"
    if d==18: return "confecciones"
    if d==19: return "cuero"
    if d==20 or (d==36 and l in "ABCD"): return "madera"
    if d in (21,22): return "papel"
    if d==23: return "combustibles"
    if d==24: return "quimicos"
    if d==25: return "caucho" if l in "AB" else "otras"
    if d==26: return "piedras"
    if d in (27,28): return "metales"
    if d in (29,30,34,35): return "vehiculos_maq"
    if d in (31,32): return "maq_electrica"
    return "otras"
def grupo(d,l):    # rama BIICA -> grupo de importaciones competidoras (los diez de talleres.py)
    if d==15: return "Alimentos y bebidas"
    if d in (17,18): return "Textiles y confecciones"
    if d==20 or (d==36 and l in "ABCD"): return "Madera y muebles"
    if d in (21,22): return "Papel e imprenta"
    if d==24: return "Quimicos"
    if d==26: return "Piedras, vidrio y ceramica"
    if d in (27,28): return "Metales"
    if d in (29,34,35): return "Vehiculos y maquinaria"
    if d in (30,31,32): return "Maquinaria electrica"
    if d==33 or (d==36 and l=="E"): return "Varios"
    return None
C=pd.read_csv(cierre_csv).set_index("grupo")
R=pd.DataFrame({"nombre":E.nombre.str.strip(),"div":E["div"],"letra":E.letra,
                "e35":E[1935],"e46":E[1946],"e53":E[1953],"e63":E[1963],"l35":L[1935],"l46":L[1946],"l53":L[1953]})
R["sector"]=[sector(d,l) for d,l in zip(R["div"],R.letra)]; R["grupo"]=[grupo(d,l) for d,l in zip(R["div"],R.letra)]
R["m"]=R.sector.map(io.coef_insumo_importado); R["imp_ins"]=R.sector.map(io.imp_sobre_insumos); R["cierre"]=R.grupo.map(C.cierre); R["coef_imp_comp"]=R.grupo.map(C.coef_imp_1946_48)/100
ok=(R.e46>0)&(R.e53>0)&(R.l46>0)&(R.l53>0); R=R[ok].copy()
R["d_estab"]=np.log(R.e53/R.e46); R["d_ocup"]=np.log(R.l53/R.l46); R["d_tam"]=R.d_ocup-R.d_estab; R["ltam46"]=np.log(R.l46/R.e46)
R["d_estab_3546"]=np.where((R.e35>0),np.log(R.e46/R.e35.where(R.e35>0)),np.nan)
R["d_estab_5363"]=np.where((R.e63>0),np.log(R.e63.where(R.e63>0)/R.e53),np.nan)
print(f"\nRamas con datos de 1946 y 1953: {len(R)} | sectores de la matriz: {R.sector.nunique()} | con grupo de importaciones competidoras: {R.cierre.notna().sum()}")

# --- 3. Regresiones por rama; errores agrupados por sector y prueba de permutacion de signos (wild cluster bootstrap restringido)
def mco_cl(y,X,g):
    n,k=X.shape; pan=np.linalg.inv(X.T@X); b=pan@X.T@y; u=y-X@b; gs=np.unique(g); G=len(gs)
    meat=sum(np.outer(X[g==c].T@u[g==c],X[g==c].T@u[g==c]) for c in gs)
    V=pan@meat@pan*(G/(G-1))*((n-1)/(n-k)); return b,np.sqrt(np.diag(V)),G
def wild_p(y,X,g,j):
    # se impone la hipotesis nula (coeficiente j = 0) y se recorren TODAS las combinaciones de signos por grupo (2^G): no hay sorteo ni semilla
    b,ee,G=mco_cl(y,X,g); t0=b[j]/ee[j]; Xr=np.delete(X,j,axis=1); br=np.linalg.lstsq(Xr,y,rcond=None)[0]; fr=Xr@br; ur=y-fr
    gs=np.unique(g); idx=np.searchsorted(gs,g); n,k=X.shape; pan=np.linalg.inv(X.T@X)
    W=np.array(list(itertools.product([-1.0,1.0],repeat=G)))
    Y=fr[None,:]+ur[None,:]*W[:,idx]; B=Y@X@pan; U=Y-B@X.T
    meat=np.zeros((len(W),k,k))
    for c in range(G):
        s=U[:,idx==c]@X[idx==c]; meat+=s[:,:,None]*s[:,None,:]
    V=np.einsum("ab,rbc,cd->rad",pan,meat,pan)*(G/(G-1))*((n-1)/(n-k)); ts=B[:,j]/np.sqrt(V[:,j,j])
    return float(np.mean(np.abs(ts)>=abs(t0)-1e-9))
def reg(dep,xs,cl,et,d=R):
    s=d.dropna(subset=[dep]+xs+[cl]); y=s[dep].values; X=np.column_stack([np.ones(len(s))]+[s[x].values for x in xs]); g=s[cl].values
    b,ee,G=mco_cl(y,X,g); fila=dict(especificacion=et,dependiente=dep,ramas=len(s),grupos=G)
    for i,x in enumerate(xs,1):
        fila[f"coef_{x}"]=b[i]; fila[f"ee_{x}"]=ee[i]; fila[f"p_{x}"]=wild_p(y,X,g,i)
    return fila
F=[reg("d_estab",["m"],"sector","1 establecimientos 1946-53, solo insumos importados"),
   reg("d_estab",["m","ltam46"],"sector","2 idem, con tamanio medio de 1946"),
   reg("d_estab",["m","cierre"],"grupo","3 idem, con cierre de importaciones competidoras"),
   reg("d_estab",["m","cierre","ltam46"],"grupo","4 idem, con cierre y tamanio"),
   reg("d_ocup",["m"],"sector","5 ocupados 1946-53"),
   reg("d_tam",["m"],"sector","6 tamanio medio 1946-53"),
   reg("d_estab_3546",["m"],"sector","7 PLACEBO establecimientos 1935-46"),
   reg("d_estab_5363",["m"],"sector","8 establecimientos 1953-63"),
   reg("d_estab_3546",["m","cierre"],"grupo","9 PLACEBO establecimientos 1935-46, con cierre"),
   reg("d_estab",["m"],"sector","10 establecimientos 1946-53, sin tabaco ni combustibles",R[~R.sector.isin(["tabaco","combustibles"])]),
   reg("d_estab",["imp_ins"],"sector","11 establecimientos 1946-53, importaciones sobre insumos totales")]
T=pd.DataFrame(F); pd.set_option("display.width",260); pd.set_option("display.max_columns",30)
print("\nRegresiones por rama (m = importaciones intermedias por peso de produccion, 1950). ee agrupados; p por permutacion de signos entre grupos")
print(T.round(3).to_string(index=False))

# --- 4. Lo mismo agregado a los 15 sectores de la matriz
S=R.groupby("sector")[["e35","e46","e53","e63","l46","l53"]].sum()
S["m"]=io.coef_insumo_importado; S["d_estab"]=np.log(S.e53/S.e46); S["d_ocup"]=np.log(S.l53/S.l46); S["d_tam"]=S.d_ocup-S.d_estab
S["d_estab_3546"]=np.log(S.e46/S.e35); S["d_estab_5363"]=np.log(S.e63/S.e53); S["ramas"]=R.groupby("sector").size()
S=S.sort_values("m")
print("\nPor sector de la matriz (ordenado por dependencia de insumos importados)")
print(S[["ramas","m","e46","e53","d_estab","d_ocup","d_tam","d_estab_3546"]].round(3).to_string())
def rangos(x,y,d=S):
    a=d[x].rank().values; b=d[y].rank().values; n=len(d); r=np.corrcoef(a,b)[0,1]; rng=np.random.default_rng(20261205)
    P=np.array([rng.permutation(b) for _ in range(20000)]); az=(a-a.mean())/a.std(); perm=((P-P.mean(1,keepdims=True))/P.std(1,keepdims=True))@az/n
    return r,float(np.mean(np.abs(perm)>=abs(r)-1e-12)),n
print("\nCorrelacion de rangos con m, 15 sectores (p por permutacion):")
K=[]
for y,et in [("d_estab","establecimientos 1946-53"),("d_ocup","ocupados 1946-53"),("d_tam","tamanio medio 1946-53"),("d_estab_3546","PLACEBO establecimientos 1935-46"),("d_estab_5363","establecimientos 1953-63")]:
    r,p,n=rangos("m",y); K.append(dict(variable=et,correlacion_de_rangos=r,p=p,sectores=n)); print(f"  {et}: {r:.2f} (p = {p:.2f}, n = {n})")
sin=S.drop(index=["combustibles","tabaco"])
r,p,n=rangos("m","d_estab",sin); print(f"  establecimientos 1946-53 sin combustibles ni tabaco: {r:.2f} (p = {p:.2f}, n = {n})")
K.append(dict(variable="establecimientos 1946-53 sin combustibles ni tabaco",correlacion_de_rangos=r,p=p,sectores=n))

io.round(4).to_csv(f"{out}/cepal1959_matriz_1950_sectores_industriales.csv",index_label="sector")
R.drop(columns=["div","letra"]).round(4).to_csv(f"{out}/talleres_1946_1953_e_insumos_importados_por_rama.csv",index_label="rama_biica")
S.round(4).to_csv(f"{out}/talleres_1946_1953_e_insumos_importados_por_sector.csv")
T.round(4).to_csv(f"{out}/regresiones_talleres_insumos_importados.csv",index=False)
pd.DataFrame(K).round(3).to_csv(f"{out}/correlaciones_talleres_insumos_importados_por_sector.csv",index=False)
