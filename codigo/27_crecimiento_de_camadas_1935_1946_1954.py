# Crecimiento de las camadas de fundacion entre los censos de 1935, 1946 y 1954: antes y despues de 1946.
# Pregunta: los establecimientos que ya existian, crecieron mas lento despues de 1946 que antes?
# Datos: cuadros de antiguedad de los censos industriales de 1935, 1946 y 1954 (censos_1935_1946_1954_anio_fundacion.csv).
# Los obreros de 1954 son de 1953 y el recuento de establecimientos es de julio de 1954: se toman 11 anios para 1935-1946 y 7,5 para 1946-1954.
# Uso: python crecimiento_de_camadas_1935_1946_1954.py censos_1935_1946_1954_anio_fundacion.csv salida
import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
f, out = sys.argv[1:3]
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
d=pd.read_csv(f); d=d[d.anio_fundacion!="Indeterminado"].copy(); d["personal"]=d.empleados+d.obreros
T1,T2=11.0,7.5
def fila(c,nombre): return d[(d.censo==c)&(d.anio_fundacion.isin(nombre))][["establecimientos","obreros","personal"]].sum()
# camadas que se pueden seguir; las dos ultimas no coinciden exactamente entre censos (1936-41 y 1942-46 en 1946; 1936-40 y 1941-45 en 1954)
CAM=[("1871-1890",1880.5,["1871-1890"],["1871-1890"],["1871-1890"]),("1891-1900",1895.5,["1891-1900"],["1891-1900"],["1891-1900"]),
     ("1901-1910",1905.5,["1901-1910"],["1901-1910"],["1901-1910"]),("1911-1920",1915.5,["1911-1920"],["1911-1920"],["1911-1920"]),
     ("1921-1925",1923,["1921-1925"],["1921-1925"],["1921-1925"]),("1926-1930",1928,["1926-1930"],["1926-1930"],["1926-1930"]),
     ("1931-1935",1933,["1931-1935"],["1931-1935"],["1931-1935"]),
     ("1936-1941 (1936-40 en 1954)",1938.5,None,["1936-1941"],["1936-1940"]),("1942-1946 (1941-45 en 1954)",1944,None,["1942-1946"],["1941-1945"]),
     ("1936-1946 (1936-45 en 1954)",1941,None,["1936-1941","1942-1946"],["1936-1940","1941-1945"])]
F=[]
for nom,medio,a,b,c in CAM:
    x35=fila(1935,a) if a else None; x46=fila(1946,b); x54=fila(1954,c)
    for per,x0,x1,T,ini in (("1935-1946",x35,x46,T1,1935),("1946-1954",x46,x54,T2,1946)):
        if x0 is None: continue
        F.append(dict(camada=nom,periodo=per,edad_al_inicio=ini-medio,estab_inicio=x0.establecimientos,estab_fin=x1.establecimientos,
                      obreros_por_estab_inicio=x0.obreros/x0.establecimientos,obreros_por_estab_fin=x1.obreros/x1.establecimientos,
                      crec_tamanio_obreros=100*np.log((x1.obreros/x1.establecimientos)/(x0.obreros/x0.establecimientos))/T,
                      crec_tamanio_personal=100*np.log((x1.personal/x1.establecimientos)/(x0.personal/x0.establecimientos))/T,
                      crec_obreros_camada=100*np.log(x1.obreros/x0.obreros)/T,crec_personal_camada=100*np.log(x1.personal/x0.personal)/T,
                      crec_establecimientos=100*np.log(x1.establecimientos/x0.establecimientos)/T))
C=pd.DataFrame(F)
print("Crecimiento anual (% por anio, en logaritmos) de cada camada de fundacion entre censos")
print(C[["camada","periodo","edad_al_inicio","estab_inicio","estab_fin","obreros_por_estab_inicio","obreros_por_estab_fin","crec_tamanio_obreros","crec_tamanio_personal","crec_obreros_camada","crec_establecimientos"]].round(2).to_string(index=False))
# 1. La misma camada, antes y despues
base=C[~C.camada.str.contains("en 1954")]; p=base.pivot(index="camada",columns="periodo",values=["crec_tamanio_obreros","crec_tamanio_personal","crec_obreros_camada","crec_establecimientos"])
print("\n1. La misma camada en los dos periodos (siete camadas fundadas entre 1871 y 1935): diferencia 1946-1954 menos 1935-1946, puntos por anio")
R=[]
for v,et in (("crec_tamanio_obreros","obreros por establecimiento"),("crec_tamanio_personal","personal por establecimiento"),("crec_obreros_camada","obreros de la camada"),("crec_establecimientos","establecimientos de la camada")):
    a=p[v]["1935-1946"]; b=p[v]["1946-1954"]; dif=b-a
    R.append(dict(variable=et,media_1935_1946=a.mean(),media_1946_1954=b.mean(),diferencia_media=dif.mean(),camadas_que_crecen_menos_despues=int((dif<0).sum()),camadas=len(dif)))
R=pd.DataFrame(R); print(R.round(2).to_string(index=False))
# 2. A la misma edad: una camada en 1935-1946 contra la camada que tenia esa edad en 1946
PARES=[("1931-1935","1942-1946 (1941-45 en 1954)"),("1926-1930","1936-1941 (1936-40 en 1954)"),("1921-1925","1931-1935"),("1911-1920","1921-1925"),("1901-1910","1911-1920"),("1891-1900","1901-1910"),("1871-1890","1891-1900")]
G=[]
for antes,desp in PARES:
    a=C[(C.camada==antes)&(C.periodo=="1935-1946")].iloc[0]; b=C[(C.camada==desp)&(C.periodo=="1946-1954")].iloc[0]
    G.append(dict(camada_1935_1946=antes,edad=a.edad_al_inicio,camada_1946_1954=desp,edad_=b.edad_al_inicio,
                  tamanio_antes=a.crec_tamanio_obreros,tamanio_despues=b.crec_tamanio_obreros,obreros_antes=a.crec_obreros_camada,obreros_despues=b.crec_obreros_camada,
                  estab_antes=a.crec_establecimientos,estab_despues=b.crec_establecimientos))
G=pd.DataFrame(G); print("\n2. A la misma edad (% por anio): crecimiento del tamanio medio, de los obreros de la camada y de sus establecimientos")
print(G.round(2).to_string(index=False))
print(f"   pares en los que el tamanio medio crece menos despues de 1946: {int((G.tamanio_despues<G.tamanio_antes).sum())} de {len(G)}; "
      f"en los que los obreros de la camada crecen menos: {int((G.obreros_despues<G.obreros_antes).sum())} de {len(G)}")
print(f"   medias: tamanio {G.tamanio_antes.mean():.2f} antes y {G.tamanio_despues.mean():.2f} despues; obreros de la camada {G.obreros_antes.mean():.2f} y {G.obreros_despues.mean():.2f}")
C.round(4).to_csv(f"{out}/crecimiento_de_camadas_1935_1946_1954.csv",index=False); G.round(4).to_csv(f"{out}/crecimiento_de_camadas_a_la_misma_edad.csv",index=False)
R.round(4).to_csv(f"{out}/crecimiento_de_camadas_antes_y_despues_de_1946.csv",index=False)
