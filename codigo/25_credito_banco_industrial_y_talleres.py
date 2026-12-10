# Credito del Banco Industrial por rama (1946-1953) y cambio de los establecimientos entre los censos de 1946 y 1954.
# Credito: Belini (2014), Convenciendo al capital, cuadro 5.1 (distribucion de los prestamos ordinarios por rama, % del total otorgado) y
#          cuadro 5.2 (total otorgado, miles de pesos de 1950), elaborados por el autor con las Memorias del Banco de Credito Industrial Argentino.
# Produccion de 1946 por rama, a precios de 1950: CEPAL (1959), vol. II, anexo B, cuadro I-A. Establecimientos y ocupados: BIICA.
# Uso: python credito_banco_industrial_y_talleres.py BIICA.xlsx cepal1959_produccion_por_rama.csv salida
import sys, itertools, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
biica, prod_csv, out = sys.argv[1:4]
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
A=list(range(1944,1956))
C51={"Alimentos, bebidas y tabaco":[17.4,23.0,24.8,12.2,15.5,10.0,11.4,12.1,14.8,13.6,13.7,17.9],
     "Textiles y sus manufacturas":[13.3,13.9,8.6,15,10.8,14.6,22.1,27.5,30,25.2,21.7,28.2],   # 1949: el cuadro 5.1 imprime 22,1; el monto del cuadro 5.2 da 14,6 y con ese valor el anio suma 100
     "Productos forestales":[3.3,5.7,4.9,3.6,3.5,3.6,4.1,3.8,4.8,4,3.9,5],
     "Papel, carton y sus artefactos":[2.9,2.3,1.2,0.6,0.4,0.6,0.8,1.2,0.9,1.1,0.8,1.2],
     "Imprenta y publicaciones":[0.7,1.4,1.5,1.3,0.9,0.5,0.7,1.2,1.4,0.9,0.9,1.4],
     "Productos quimicos y farmaceuticos":[11.6,9.1,19.1,8.5,7.6,6.1,5.6,6.0,6.7,7,4.2,6.2],
     "Petroleo, carbon y sus derivados":[0,0,0.1,0,0.1,0.2,0.2,0.1,0.1,0.1,0.1,0.1],
     "Caucho y sus manufacturas":[0.4,0.7,0.1,0.3,0.2,0.5,0.2,0.3,0.7,0.9,0.4,0.7],
     "Cuero y sus manufacturas":[2.3,2.5,2,1.2,1.2,0.9,5.1,1.4,1.7,1.3,2.6,2.6],
     "Piedra, tierra, vidrios y ceramica":[5.8,2.4,3.1,1.2,3.3,2.2,2.7,2.7,3.7,3.5,4.8,4.5],
     "Metales y sus manufacturas":[30.6,9.7,9.2,9.2,7.1,8.1,8.9,9.1,10.1,10.2,9.3,8.1],
     "Maquinaria y vehiculos":[6.0,11.0,10.7,7.6,8.0,6.3,6.9,6.9,11.9,17.6,26.9,13.2],
     "Fabricas de electricidad":[0,0.5,0.2,0.8,2.7,7.8,7.6,4.6,0.8,0.6,0.8,0.8],
     "Empresas de construccion":[0,12.2,9.1,10.3,10.6,8.9,11.7,5.9,6.1,6.2,4.9,5],
     "Yacimientos, canteras y minas":[0.4,0.5,1.5,1.4,1.7,1,0.6,1.2,1.6,1.7,1.7,1.4],
     "Varios":[5.4,5.1,3.9,1.5,1.6,2.6,1.6,2,2.5,2.4,2,1.9],
     "Otras actividades":[0,0,0,25.3,24.2,26.1,0,0,0,0,0,0]}
TOT=dict(zip(A,[55980.63,258406.86,532263.46,1630238.55,2247019.23,1933639.63,2148712.50,2387333.58,1461034.85,1846194.93,2350014.41,1947677.80]))   # miles de pesos de 1950
# columnas A a D del cuadro 5.2 (alimentacion y bebidas, textil, metales, maquinarias y vehiculos), para controlar la transcripcion
C52={"Alimentos, bebidas y tabaco":[9714.58,59469.41,131912.88,199395.82,349117.54,193427.44,244748.30,288659.93,216285.35,251087.26,322885.81,348546.44],
     "Textiles y sus manufacturas":[7456.88,35922.55,45800.19,243638.00,243078.15,282178.90,474151.80,656099.19,438210.50,464583.29,509277.18,550092.48],
     "Metales y sus manufacturas":[17135.42,25088.24,49064.04,149467.82,158817.54,156619.39,192078.00,217897.43,146768.02,189070.96,219052.03,157610.44],
     "Maquinaria y vehiculos":[3381.25,28457.65,56823.65,123912.36,180073.23,121974.39,147525.70,164110.00,174453.37,324067.21,631047.49,257384.04]}
P=pd.DataFrame(C51,index=A).T; print("Cuadro 5.1: suma de cada anio (desde 1950 el cuadro no imprime el renglon de otras actividades y no llega a 100):",P.sum().round(1).to_dict())
dif=max(abs(100*np.array(C52[k])/np.array([TOT[a] for a in A])-P.loc[k].values).max() for k in C52)
print(f"Control con el cuadro 5.2: diferencia maxima entre la participacion impresa y la que sale de los montos de las cuatro ramas con monto: {dif:.2f} puntos")
CR=P.mul(pd.Series(TOT),axis=1)/100          # credito real por rama y anio, miles de pesos de 1950
prod=pd.read_csv(prod_csv).set_index("rama").produccion_1946      # millones de pesos de 1950
GR={"Alimentos, bebidas y tabaco":(["Alimentos, bebidas y tabaco"],["alimentos_y_bebidas","tabaco"]),
    "Textiles y confecciones":(["Textiles y sus manufacturas"],["textiles","confecciones"]),
    "Madera y muebles":(["Productos forestales"],["madera"]),
    "Papel e imprenta":(["Papel, carton y sus artefactos","Imprenta y publicaciones"],["papel_e_imprenta"]),
    "Quimicos":(["Productos quimicos y farmaceuticos"],["quimicos"]),
    "Petroleo y derivados":(["Petroleo, carbon y sus derivados"],["derivados_del_petroleo"]),
    "Caucho":(["Caucho y sus manufacturas"],["caucho"]),
    "Cuero":(["Cuero y sus manufacturas"],["cuero"]),
    "Piedras, vidrio y ceramica":(["Piedra, tierra, vidrios y ceramica"],["piedras_vidrio_ceramica"]),
    "Metales":(["Metales y sus manufacturas"],["metales"]),
    "Maquinaria y vehiculos":(["Maquinaria y vehiculos"],["vehiculos_y_maquinaria","maquinaria_electrica"]),
    "Varios":(["Varios"],["varios"])}
def grupo(d,l):
    if d in (15,16): return "Alimentos, bebidas y tabaco"
    if d in (17,18): return "Textiles y confecciones"
    if d==19: return "Cuero"
    if d==20 or (d==36 and l in "ABCD"): return "Madera y muebles"
    if d in (21,22): return "Papel e imprenta"
    if d==23: return "Petroleo y derivados"
    if d==24: return "Quimicos"
    if d==25: return "Caucho"
    if d==26: return "Piedras, vidrio y ceramica"
    if d in (27,28): return "Metales"
    if d in (29,30,31,32,34,35): return "Maquinaria y vehiculos"
    return "Varios"
T=pd.DataFrame({g:dict(credito_1946_53=CR.loc[r,list(range(1946,1954))].sum().sum()/1000, credito_1946_49=CR.loc[r,list(range(1946,1950))].sum().sum()/1000,
                       credito_1950_53=CR.loc[r,list(range(1950,1954))].sum().sum()/1000, produccion_1946=prod[p].sum()) for g,(r,p) in GR.items()}).T    # millones de pesos de 1950
T["intensidad"]=T.credito_1946_53/T.produccion_1946; T["intensidad_1950_53"]=T.credito_1950_53/T.produccion_1946
T["part_credito"]=100*T.credito_1946_53/T.credito_1946_53.sum(); T["part_produccion"]=100*T.produccion_1946/T.produccion_1946.sum()
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def tab(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy(); b["div"]=b["div"].astype(int); b["letra"]=b.letra.str.strip(); b["clave"]=b["div"].astype(str)+b.letra
    for y in yrs: b[y]=pd.to_numeric(b[y],errors="coerce")
    return b.set_index("clave")
E,L=tab(1),tab(2)
R=pd.DataFrame({"nombre":E.nombre.str.strip(),"e35":E[1935],"e46":E[1946],"e53":E[1953],"e63":E[1963],"l35":L[1935],"l46":L[1946],"l53":L[1953],"l63":L[1963]})
R["grupo"]=[grupo(d,l) for d,l in zip(E["div"],E.letra)]; R=R[(R.e46>0)&(R.e53>0)&(R.l46>0)&(R.l53>0)].copy()
R["x"]=np.log(R.grupo.map(T.intensidad)); R["x5053"]=np.log(R.grupo.map(T.intensidad_1950_53))
R["d_estab"]=np.log(R.e53/R.e46); R["d_ocup"]=np.log(R.l53/R.l46); R["d_tam"]=R.d_ocup-R.d_estab
R["d_estab_3546"]=np.where(R.e35>0,np.log(R.e46/R.e35.where(R.e35>0)),np.nan); R["d_tam_3546"]=np.where((R.e35>0)&(R.l35>0),np.log((R.l46/R.e46)/(R.l35.where(R.l35>0)/R.e35.where(R.e35>0))),np.nan)
R["d_tam_5363"]=np.where((R.e63>0)&(R.l63>0),np.log((R.l63.where(R.l63>0)/R.e63.where(R.e63>0))/(R.l53/R.e53)),np.nan)
S=R.groupby("grupo")[["e35","e46","e53","l35","l46","l53"]].sum(); T=T.join(S); T["ramas"]=R.groupby("grupo").size()
T["d_estab"]=np.log(T.e53/T.e46); T["d_ocup"]=np.log(T.l53/T.l46); T["d_tam"]=T.d_ocup-T.d_estab; T["d_estab_3546"]=np.log(T.e46/T.e35); T["tam_1946"]=T.l46/T.e46
T=T.sort_values("intensidad")
print("\nCredito del Banco Industrial 1946-1953 (millones de pesos de 1950) sobre la produccion de 1946, por grupo")
print(T[["ramas","credito_1946_53","produccion_1946","intensidad","part_credito","part_produccion","tam_1946","d_estab","d_ocup","d_tam","d_estab_3546"]].round(2).to_string())
def mco_cl(y,X,g):
    n,k=X.shape; pan=np.linalg.inv(X.T@X); b=pan@X.T@y; u=y-X@b; gs=np.unique(g); G=len(gs); meat=sum(np.outer(X[g==c].T@u[g==c],X[g==c].T@u[g==c]) for c in gs)
    return b,np.sqrt(np.diag(pan@meat@pan*(G/(G-1))*((n-1)/(n-k)))),G
def wild_p(y,X,g,j):
    b,ee,G=mco_cl(y,X,g); t0=b[j]/ee[j]; Xr=np.delete(X,j,axis=1); fr=Xr@np.linalg.lstsq(Xr,y,rcond=None)[0]; ur=y-fr; gs=np.unique(g); idx=np.searchsorted(gs,g); n,k=X.shape; pan=np.linalg.inv(X.T@X)
    W=np.array(list(itertools.product([-1.0,1.0],repeat=G))); Y=fr[None,:]+ur[None,:]*W[:,idx]; B=Y@X@pan; U=Y-B@X.T; meat=np.zeros((len(W),k,k))
    for c in range(G):
        s=U[:,idx==c]@X[idx==c]; meat+=s[:,:,None]*s[:,None,:]
    V=np.einsum("ab,rbc,cd->rad",pan,meat,pan)*(G/(G-1))*((n-1)/(n-k)); return float(np.mean(np.abs(B[:,j]/np.sqrt(V[:,j,j]))>=abs(t0)-1e-9))
F=[]
for dep,et in (("d_estab","establecimientos 1946-53"),("d_ocup","ocupados 1946-53"),("d_tam","ocupados por establecimiento 1946-53"),("d_estab_3546","ANTES: establecimientos 1935-46"),("d_tam_3546","ANTES: ocupados por establecimiento 1935-46"),("d_tam_5363","ocupados por establecimiento 1953-63")):
    for x,ex in (("x","credito 1946-53 / produccion 1946 (log)"),("x5053","credito 1950-53 / produccion 1946 (log)")):
        s=R.dropna(subset=[dep,x]); X=np.column_stack([np.ones(len(s)),s[x]]); b,ee,G=mco_cl(s[dep].values,X,s.grupo.values)
        F.append(dict(variable=et,exposicion=ex,ramas=len(s),grupos=G,coef=b[1],ee=ee[1],p=wild_p(s[dep].values,X,s.grupo.values,1)))
T2=pd.DataFrame(F); print("\nRegresiones por rama (errores agrupados en 12 grupos; p por prueba de signos por grupo, todas las combinaciones)"); print(T2.round(3).to_string(index=False))
rng=np.random.default_rng(20261205); K=[]
print("\nCorrelacion de rangos entre los 12 grupos con la intensidad de credito (p por permutacion, 20.000 sorteos, semilla 20261205)")
for y,ey in (("d_estab","establecimientos 1946-53"),("d_ocup","ocupados 1946-53"),("d_tam","ocupados por establecimiento 1946-53"),("d_estab_3546","ANTES: establecimientos 1935-46"),("tam_1946","tamanio medio de 1946 (nivel)")):
    xr=T.intensidad.rank().values; yr=T[y].rank().values; m=len(xr); r=np.corrcoef(xr,yr)[0,1]; Pm=np.array([rng.permutation(yr) for _ in range(20000)]); xz=(xr-xr.mean())/xr.std()
    p=float(np.mean(np.abs(((Pm-Pm.mean(1,keepdims=True))/Pm.std(1,keepdims=True))@xz/m)>=abs(r)-1e-12)); K.append(dict(variable=ey,correlacion_de_rangos=r,p=p,grupos=m)); print(f"  {ey}: {r:.2f} (p = {p:.2f}, n = {m})")
P.to_csv(f"{out}/belini2014_cuadro5_1_prestamos_por_rama.csv",index_label="rama"); pd.Series(TOT,name="total_miles_de_pesos_de_1950").to_csv(f"{out}/belini2014_cuadro5_2_total_otorgado.csv",index_label="anio")
T.round(4).to_csv(f"{out}/credito_banco_industrial_por_grupo_1946_1953.csv",index_label="grupo"); T2.round(4).to_csv(f"{out}/regresiones_credito_y_establecimientos.csv",index=False)
pd.DataFrame(K).round(3).to_csv(f"{out}/correlaciones_credito_por_grupo.csv",index=False)
