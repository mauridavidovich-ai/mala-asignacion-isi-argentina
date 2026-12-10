# La Segunda Guerra como shock de importaciones: caida de las importaciones competidoras de cada grupo de industria entre 1937-39 y 1943-45
# y cambio de los establecimientos de cada rama entre los censos de 1935 y 1946.
# Importaciones: CEPAL (1958), E/CN.12/429/Add.4, anexo IV, cuadros 4, 5, 7, 8, 9, 11 y 12 (miles de m$n a precios de 1950), transcriptos de la imagen.
# Establecimientos y ocupados: BIICA (censos de 1914, 1935, 1946 y 1954). Los diez grupos son los de talleres.py.
# Uso: python guerra_importaciones_y_establecimientos.py BIICA.xlsx salida
import sys, itertools, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
biica, out = sys.argv[1:3]
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
A=[1937,1938,1939,1943,1944,1945]
D={ (4,"alimentos"):[336985,256107,237607,134456,177931,159608], (4,"textiles_y_confecciones"):[1269417,1254722,853666,358355,341991,243075],
    (4,"farmaceuticas"):[14129,17125,13421,10756,18040,21120], (4,"otros"):[48919,49483,44817,17281,17891,24630], (4,"varios"):[240676,227411,165719,75088,80135,64648],
    (4,"total"):[1910126,1804848,1315230,595936,635988,513081],
    (5,"maquinaria_electrica"):[23152,20289,12298,2360,310,1403], (5,"automoviles"):[139008,154406,105122,7120,6233,103341], (5,"relojes"):[21689,33487,26206,4286,3497,9442],
    (5,"cubiertas_y_productos_metalicos"):[34699,30501,22708,1409,790,2640], (5,"bicicletas_y_maquinarias"):[93597,93252,74870,26795,31738,49149],
    (5,"instrumentos_fotografia_optica_musica"):[444,788,832,93,6,1], (5,"varios"):[45064,47967,34893,6064,6138,23928], (5,"total"):[357653,380690,276929,48127,48712,189904],
    (7,"hierro_y_acero"):[403884,256591,282914,59250,55985,82296], (7,"metales_no_ferrosos"):[35110,32053,29361,3233,3150,11869], (7,"productos_metalicos"):[75753,73774,81646,31820,39744,55478],
    (7,"varios"):[74209,52248,56790,13595,14255,21573], (7,"total"):[588956,414666,450711,107898,113134,171216],
    (8,"productos_agricolas"):[398776,372954,409915,273371,276220,304989], (8,"minerales_no_metalicos"):[17112,18316,18996,13061,9125,10301], (8,"textiles"):[500146,438515,322710,139780,165144,129890],
    (8,"madera_y_corcho"):[217564,221908,210620,128236,139085,118369], (8,"papel_y_celulosa"):[232204,183093,164853,136986,145162,162195], (8,"caucho"):[7145,6227,6280,6257,4962,5561],
    (8,"productos_quimicos"):[212347,197380,229831,180295,106767,147592], (8,"productos_de_petroleo"):[2542,2595,3037,841,708,1330], (8,"vidrio_cemento_ceramica"):[6462,8847,10534,16967,16434,25709],
    (8,"fotografia_y_optica"):[9335,6133,6473,4298,3570,4945], (8,"lacteos"):[2196,2068,3370,3604,2109,2203], (8,"varios"):[233616,212115,201725,131470,126464,132835],
    (8,"total"):[1839445,1670151,1588344,1035166,995750,1045919],
    (9,"piedra_arcilla_arena"):[30409,36770,35739,19599,22233,21839], (9,"madera_y_corcho"):[5597,3209,2388,988,1447,2846], (9,"vidrio_ceramica_cemento"):[69057,60670,47290,11662,14109,12200],
    (9,"hierro_y_acero"):[217148,160803,106416,9879,5490,10650], (9,"productos_metalicos"):[71158,46092,47365,7479,4162,5718],
    (9,"maquinaria_y_artefactos_electricos"):[17604,28644,28425,1899,2067,14059],     # 1943: se lee 1.809; con 1.899 la fila suma el total impreso
    (9,"metales_no_ferrosos"):[3508,2876,2621,85,79,298], (9,"varios"):[59754,48881,39104,7438,7149,9747], (9,"total"):[474235,387945,310348,59029,56736,77357],
    (11,"maquinaria"):[682385,695581,345588,55738,34402,51530], (11,"envases"):[39966,24366,26782,9752,13708,14020], (11,"herramientas"):[2052,2981,3261,346,209,835],
    (11,"varios"):[104434,104221,54153,9491,6966,9570], (11,"total"):[828837,827149,429784,75327,55285,75955],
    (12,"hierro_y_acero"):[237,150,158,0,0,21], (12,"maquinaria"):[23699,27493,20275,4197,325,2699], (12,"barcos"):[2696,3132,1058,0,58,7], (12,"equipo_ferroviario"):[56701,118087,50340,6441,5312,9015],
    (12,"automoviles"):[322180,317988,169023,6734,137,3481], (12,"varios"):[58461,67303,34723,2504,841,2195], (12,"total"):[463974,534153,275577,19876,6673,17418] }
imp=pd.DataFrame(D,index=A).T; imp.index.names=["cuadro","serie"]
for c in (4,5,7,8,9,11,12):
    x=imp.xs(c,level="cuadro"); d=(x.drop("total").sum()-x.loc["total"]).abs()
    print(f"cuadro {c}: diferencia entre la suma de las series y el total impreso, por anio: {d.astype(int).to_dict()}")
S=lambda c,s: imp.loc[(c,s)].astype(float)
G={"Alimentos y bebidas":(S(4,"alimentos")+S(8,"lacteos"),[15]), "Textiles y confecciones":(S(4,"textiles_y_confecciones")+S(8,"textiles"),[17,18]),
   "Madera y muebles":(S(8,"madera_y_corcho")+S(9,"madera_y_corcho"),[20,"36m"]), "Papel e imprenta":(S(8,"papel_y_celulosa"),[21,22]),
   "Quimicos":(S(4,"farmaceuticas")+S(8,"productos_quimicos"),[24]),
   "Piedras, vidrio y ceramica":(S(8,"vidrio_cemento_ceramica")+S(8,"minerales_no_metalicos")+S(9,"piedra_arcilla_arena")+S(9,"vidrio_ceramica_cemento"),[26]),
   "Metales":(S(7,"total")+S(9,"hierro_y_acero")+S(9,"productos_metalicos")+S(9,"metales_no_ferrosos"),[27,28]),
   "Vehiculos y maquinaria":(S(11,"total")+S(12,"total")+S(5,"automoviles")+S(5,"bicicletas_y_maquinarias"),[29,34,35]),
   "Maquinaria electrica":(S(5,"maquinaria_electrica")+S(9,"maquinaria_y_artefactos_electricos"),[30,31,32]),
   "Varios":(S(5,"relojes")+S(5,"instrumentos_fotografia_optica_musica")+S(8,"fotografia_y_optica"),[33,"36v"])}
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def tab(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy(); b["div"]=b["div"].astype(int); b["letra"]=b.letra.str.strip(); b["clave"]=b["div"].astype(str)+b.letra
    for y in yrs: b[y]=pd.to_numeric(b[y],errors="coerce")
    return b.set_index("clave")
E,L=tab(1),tab(2)
def grupo(d,l):
    for g,(_,divs) in G.items():
        for x in divs:
            if x=="36m" and d==36 and l in "ABCD": return g
            if x=="36v" and d==36 and l=="E": return g
            if x==d: return g
    return None
R=pd.DataFrame({"nombre":E.nombre.str.strip(),"e14":E[1914],"e35":E[1935],"e46":E[1946],"e53":E[1953],"l14":L[1914],"l35":L[1935],"l46":L[1946],"l53":L[1953]})
R["grupo"]=[grupo(d,l) for d,l in zip(E["div"],E.letra)]; R=R[R.grupo.notna()].copy()
T=pd.DataFrame({g:dict(imp_1937_39=m[[1937,1938,1939]].mean()/1000,imp_1943_45=m[[1943,1944,1945]].mean()/1000) for g,(m,_) in G.items()}).T
T["cambio_pct"]=100*(T.imp_1943_45/T.imp_1937_39-1); T["caida"]=-np.log(T.imp_1943_45/T.imp_1937_39)
T=T.join(R.groupby("grupo")[["e14","e35","e46","e53","l35","l46","l53"]].sum())
T["d_estab_3546"]=np.log(T.e46/T.e35); T["d_ocup_3546"]=np.log(T.l46/T.l35); T["d_tam_3546"]=T.d_ocup_3546-T.d_estab_3546; T["d_estab_1435"]=np.log(T.e35/T.e14); T["d_estab_4653"]=np.log(T.e53/T.e46)
T=T.sort_values("caida"); print("\nImportaciones competidoras (millones de m$n de 1950) y establecimientos, por grupo")
print(T[["imp_1937_39","imp_1943_45","cambio_pct","e35","e46","d_estab_3546","d_ocup_3546","d_tam_3546","d_estab_1435","d_estab_4653"]].round(2).to_string())
R["caida"]=R.grupo.map(T.caida)
def dl(a,b): ok=(R[a]>0)&(R[b]>0); return np.where(ok,np.log(R[b].where(ok)/R[a].where(ok)),np.nan)
R["d_estab_3546"]=dl("e35","e46"); R["d_ocup_3546"]=dl("l35","l46"); R["d_tam_3546"]=R.d_ocup_3546-R.d_estab_3546; R["d_estab_1435"]=dl("e14","e35"); R["d_estab_4653"]=dl("e46","e53")
def mco_cl(y,X,g):
    n,k=X.shape; pan=np.linalg.inv(X.T@X); b=pan@X.T@y; u=y-X@b; gs=np.unique(g); Gn=len(gs); meat=sum(np.outer(X[g==c].T@u[g==c],X[g==c].T@u[g==c]) for c in gs)
    return b,np.sqrt(np.diag(pan@meat@pan*(Gn/(Gn-1))*((n-1)/(n-k)))),Gn
def wild_p(y,X,g,j):
    b,ee,Gn=mco_cl(y,X,g); t0=b[j]/ee[j]; Xr=np.delete(X,j,axis=1); fr=Xr@np.linalg.lstsq(Xr,y,rcond=None)[0]; ur=y-fr; gs=np.unique(g); idx=np.searchsorted(gs,g); n,k=X.shape; pan=np.linalg.inv(X.T@X)
    W=np.array(list(itertools.product([-1.0,1.0],repeat=Gn))); Y=fr[None,:]+ur[None,:]*W[:,idx]; B=Y@X@pan; U=Y-B@X.T; meat=np.zeros((len(W),k,k))
    for c in range(Gn):
        s=U[:,idx==c]@X[idx==c]; meat+=s[:,:,None]*s[:,None,:]
    V=np.einsum("ab,rbc,cd->rad",pan,meat,pan)*(Gn/(Gn-1))*((n-1)/(n-k)); return float(np.mean(np.abs(B[:,j]/np.sqrt(V[:,j,j]))>=abs(t0)-1e-9))
F=[]
for dep,et in (("d_estab_3546","establecimientos 1935-46"),("d_ocup_3546","obreros 1935-46"),("d_tam_3546","obreros por establecimiento 1935-46"),("d_estab_1435","ANTES: establecimientos 1914-35"),("d_estab_4653","DESPUES: establecimientos 1946-53")):
    s=R.dropna(subset=[dep,"caida"]); X=np.column_stack([np.ones(len(s)),s.caida]); b,ee,Gn=mco_cl(s[dep].values,X,s.grupo.values)
    F.append(dict(variable=et,ramas=len(s),grupos=Gn,coef=b[1],ee=ee[1],p=wild_p(s[dep].values,X,s.grupo.values,1)))
T2=pd.DataFrame(F); print("\nCoeficiente de la caida de importaciones de la guerra (log) en el cambio de cada rama (errores agrupados en 10 grupos; p por prueba de signos por grupo)"); print(T2.round(3).to_string(index=False))
print("\nCorrelacion de rangos entre los diez grupos (p exacto por permutacion)")
def rangos(x,y):
    xr=T[x].rank().values; yr=T[y].rank().values; m=len(xr); r=np.corrcoef(xr,yr)[0,1]; P=np.array(list(itertools.permutations(yr))); xz=(xr-xr.mean())/xr.std()
    return r,float(np.mean(np.abs(((P-P.mean(1,keepdims=True))/P.std(1,keepdims=True))@xz/m)>=abs(r)-1e-12))
K=[]
for y,ey in (("d_estab_3546","establecimientos 1935-46"),("d_ocup_3546","obreros 1935-46"),("d_tam_3546","obreros por establecimiento 1935-46"),("d_estab_1435","ANTES: establecimientos 1914-35"),("d_estab_4653","DESPUES: establecimientos 1946-53")):
    r,p=rangos("caida",y); K.append(dict(variable=ey,correlacion_de_rangos=r,p=p,grupos=len(T))); print(f"  {ey}: {r:.2f} (p = {p:.2f})")
imp.to_csv(f"{out}/cepal1958_importaciones_1937_1939_y_1943_1945.csv"); T.round(4).to_csv(f"{out}/guerra_importaciones_y_establecimientos_por_grupo.csv",index_label="grupo")
T2.round(4).to_csv(f"{out}/regresiones_guerra_y_establecimientos.csv",index=False); pd.DataFrame(K).round(3).to_csv(f"{out}/correlaciones_guerra_por_grupo.csv",index=False)
