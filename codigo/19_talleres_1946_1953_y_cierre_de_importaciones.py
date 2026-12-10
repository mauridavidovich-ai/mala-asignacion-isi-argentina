# Entrada de establecimientos 1946-1953 por grupo de industria y cierre de las importaciones competidoras.
# Importaciones: CEPAL (1958), anexo IV, valores constantes de 1950 (miles de m$n). Produccion: CEPAL (1959), vol. II, anexo B (millones de m$n de 1950).
# Establecimientos y ocupados: BIICA (censos de 1935, 1946 y 1954, este ultimo con datos de 1953, y 1963).
import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
imp=pd.read_csv(sys.argv[1]); prod=pd.read_csv(sys.argv[2]).set_index("rama"); biica=sys.argv[3]
A=[str(a) for a in range(1946,1956)]
# control: cada cuadro suma su total
for c in (4,5,8,9):
    x=imp[imp.cuadro==c]; s=x[x.serie!="total"][A].sum(); t=x[x.serie=="total"][A].iloc[0]
    print(f"cuadro {c}: diferencia maxima con el total impreso {int((s-t).abs().max())}")
S=lambda c,s: imp[(imp.cuadro==c)&(imp.serie==s)][A].iloc[0].astype(float)
G={ "Alimentos y bebidas": (S(4,"alimentos")+S(8,"lacteos"), ["alimentos_y_bebidas"], [15]),
    "Textiles y confecciones": (S(4,"textiles_y_confecciones")+S(8,"textiles"), ["textiles","confecciones"], [17,18]),
    "Madera y muebles": (S(8,"madera_y_corcho")+S(9,"madera_y_corcho"), ["madera"], [20,"36m"]),
    "Papel e imprenta": (S(8,"papel_y_celulosa"), ["papel_e_imprenta"], [21,22]),
    "Quimicos": (S(4,"farmaceuticas")+S(8,"productos_quimicos"), ["quimicos"], [24]),
    "Piedras, vidrio y ceramica": (S(8,"vidrio_cemento_ceramica")+S(8,"minerales_no_metalicos")+S(9,"piedra_arcilla_arena")+S(9,"vidrio_ceramica_cemento"), ["piedras_vidrio_ceramica"], [26]),
    "Metales": (S(7,"total")+S(9,"hierro_y_acero")+S(9,"productos_metalicos")+S(9,"metales_no_ferrosos"), ["metales"], [27,28]),
    "Vehiculos y maquinaria": (S(11,"total")+S(12,"total")+S(5,"automoviles")+S(5,"bicicletas_y_maquinarias"), ["vehiculos_y_maquinaria"], [29,34,35]),
    "Maquinaria electrica": (S(5,"maquinaria_electrica")+S(9,"maquinaria_y_artefactos_electricos"), ["maquinaria_electrica"], [30,31,32]),
    "Varios": (S(5,"relojes")+S(5,"instrumentos_fotografia_optica_musica")+S(8,"fotografia_y_optica"), ["varios"], [33,"36v"]) }
yrs=[1914,1935,1946,1953,1963,1973,1984,1993,2003]
def ramas(n):
    d=pd.read_excel(biica,sheet_name=f"TABLA {n}",header=None).iloc[3:,:13]; d.columns=["div","letra","nombre",1895]+yrs
    d=d[d.nombre.notna()].reset_index(drop=True); t=d.index[d.nombre.str.strip()=="INDUSTRIA MANUFACTURERA"]
    b=d.loc[t[0]+1:t[1]-1].copy(); b["div"]=b["div"].ffill(); b=b[b.letra.notna()].copy()
    for y in yrs: b[y]=pd.to_numeric(b[y],errors="coerce")
    b["div"]=b["div"].astype(int); b["letra"]=b.letra.str.strip(); return b
E,L=ramas(1),ramas(2)
def sel(b,divs):
    m=pd.Series(False,index=b.index)
    for d in divs:
        if d=="36m": m|=(b["div"]==36)&b.letra.isin(list("ABCD"))
        elif d=="36v": m|=(b["div"]==36)&(b.letra=="E")
        else: m|=b["div"]==d
    return b[m]
F=[]
for g,(m,pr,divs) in G.items():
    e=sel(E,divs)[[1935,1946,1953,1963]].sum(); l=sel(L,divs)[[1935,1946,1953,1963]].sum()
    m0=m[["1946","1947","1948"]].mean(); m1=m[["1951","1952","1953","1954"]].mean(); p46=prod.loc[pr,"produccion_1946"].sum()*1000
    F.append(dict(grupo=g,imp_1946_48=m0/1000,imp_1951_54=m1/1000,cambio_imp_pct=100*(m1/m0-1),prod_1946=p46/1000,coef_imp_1946_48=100*m0/(m0+p46),
                  estab_1946=e[1946],estab_1953=e[1953],d_estab_4653=100*(e[1953]/e[1946]-1),d_ocup_4653=100*(l[1953]/l[1946]-1),
                  tam_1946=l[1946]/e[1946],tam_1953=l[1953]/e[1953],d_estab_3546=100*(e[1946]/e[1935]-1),d_estab_5363=100*(e[1963]/e[1953]-1)))
T=pd.DataFrame(F).set_index("grupo"); pd.set_option("display.width",260)
print(T.round(1).to_string())
T["cierre"]=-np.log(1+T.cambio_imp_pct/100); T["ld46"]=np.log(1+T.d_estab_4653/100); T["ld35"]=np.log(1+T.d_estab_3546/100); T["ld53"]=np.log(1+T.d_estab_5363/100)
T["dtam"]=np.log(T.tam_1953/T.tam_1946); T["locup"]=np.log(1+T.d_ocup_4653/100)
def rel(x,y,et):
    r=T[x].rank().corr(T[y].rank()); X=np.column_stack([np.ones(len(T)),T[x]]); b=np.linalg.lstsq(X,T[y],rcond=None)[0]; u=T[y]-X@b
    n,k=X.shape; pan=np.linalg.inv(X.T@X); ee=np.sqrt(np.diag(pan@(X.T@(X*u.values[:,None]**2))@pan)*n/(n-k))
    print(f"{et}: correlacion de rangos {r:.2f} | pendiente {b[1]:.2f} (ee robusto {ee[1]:.2f}) | n={n}")
print("\nCierre = caida (log) de las importaciones competidoras entre 1946-48 y 1951-54")
rel("cierre","ld46","establecimientos 1946-1953 sobre cierre"); rel("cierre","locup","ocupados 1946-1953 sobre cierre"); rel("cierre","dtam","tamanio medio 1946-1953 sobre cierre")
rel("cierre","ld35","PLACEBO establecimientos 1935-1946 sobre cierre"); rel("cierre","ld53","establecimientos 1953-1963 sobre cierre")
rel("coef_imp_1946_48","ld46","establecimientos 1946-1953 sobre coeficiente de importacion inicial")
T.round(3).to_csv(sys.argv[4])
