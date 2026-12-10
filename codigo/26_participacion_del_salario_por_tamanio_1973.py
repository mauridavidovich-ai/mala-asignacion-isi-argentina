# 1973: participacion del salario en el valor agregado segun el tamanio, dentro de cada rama.
# Separa dos lecturas de la brecha por tamanio: renta retenida por la planta grande (la participacion del salario cae con el tamanio)
# o renta repartida / costo laboral mayor (el salario sube a la par del valor agregado por ocupado y la participacion queda plana).
# Datos: CNE 1974, cuadro 1 l), filas controladas. Sin tabaco ni refinacion de petroleo.
# Uso: python participacion_del_salario_por_tamanio_1973.py cne1974_cuadro1l_escalas_controladas.csv salida
import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
f, out = sys.argv[1:3]
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
e=pd.read_csv(f); v=e[e.verificada&(e.valor_agregado>0)&(e.personal_total>0)&(e.personal_remunerado>0)&(e.sueldos_salarios>0)&(e.remuneracion_total>0)].copy()
v=v[~(v.rama_ciiu_rev2//10).isin([3530,3140])]
v=v[(v.personal_remunerado<=v.personal_total)&(v.remuneracion_total<v.valor_agregado)]
v["ls"]=np.log(v.personal_total/v.establecimientos)
v["l_va"]=np.log(v.valor_agregado/v.personal_total)                                   # valor agregado por ocupado
v["l_sal"]=np.log(v.sueldos_salarios/v.personal_remunerado)                           # sueldos y salarios por remunerado
v["l_rem"]=np.log(v.remuneracion_total/v.personal_remunerado)                         # remuneracion total por remunerado
v["l_asal"]=np.log(v.personal_remunerado/v.personal_total)                            # remunerados sobre ocupados
v["l_part"]=np.log(v.remuneracion_total/v.valor_agregado)                             # participacion de la remuneracion en el valor agregado
v["l_part_imp"]=np.log((v.remuneracion_total/v.personal_remunerado)*v.personal_total/v.valor_agregado)   # idem, imputando a duenios y familiares la remuneracion media de los remunerados
v["l_exc"]=np.log((v.valor_agregado-v.remuneracion_total)/v.personal_total)           # excedente (valor agregado menos remuneracion) por ocupado
def fe(d,dep,g="rama_ciiu_rev2",pond=True):
    s=d.dropna(subset=[dep]).copy(); s=s[s.groupby(g)[dep].transform("size")>=2]; w=s.personal_total.values.astype(float) if pond else np.ones(len(s))
    dm=lambda c: (s[c].values-pd.Series(s[c].values*w).groupby(s[g].values).transform("sum").values/pd.Series(w).groupby(s[g].values).transform("sum").values)*np.sqrt(w)
    y=dm(dep); X=dm("ls")[:,None]; pan=np.linalg.inv(X.T@X); b=pan@X.T@y; u=y-X@b; gg=s[g].values
    meat=sum(np.outer(X[gg==c].T@u[gg==c],X[gg==c].T@u[gg==c]) for c in np.unique(gg)); G=len(np.unique(gg)); n=len(s); k=1+G
    return b[0],float(np.sqrt(np.diag(pan@meat@pan)*(G/(G-1))*((n-1)/(n-k)))[0]),n,G
VARS=(("l_va","valor agregado por ocupado"),("l_sal","sueldos y salarios por remunerado"),("l_rem","remuneracion total por remunerado"),("l_asal","remunerados sobre ocupados"),
      ("l_part","participacion de la remuneracion en el valor agregado"),("l_part_imp","participacion, imputando remuneracion a duenios y familiares"),("l_exc","excedente por ocupado"))
F=[]
for muestra,d in (("todas las escalas",v),("11 ocupados y mas",v[v.codigo_escala>=5]),("51 ocupados y mas",v[v.codigo_escala>=9])):
    for col,et in VARS:
        b,ee,n,G=fe(d,col); b2,ee2,_,_=fe(d,col,pond=False); F.append(dict(muestra=muestra,variable=et,elasticidad=b,ee=ee,elasticidad_sin_ponderar=b2,ee_sin_ponderar=ee2,filas=n,ramas=G))
T=pd.DataFrame(F); print("Elasticidad al tamanio dentro de la rama, 1973 (efectos fijos de rama a 5 digitos; ponderado por personal; errores agrupados por rama)")
print(T.round(3).to_string(index=False))
# niveles por tamanio, a composicion de ramas constante: se promedia dentro de cada rama y luego entre ramas con el peso de la rama
v["t"]=np.select([v.codigo_escala<=4,v.codigo_escala<=8,v.codigo_escala<=10,v.codigo_escala<=12],["hasta 10","11 a 50","51 a 100","101 a 300"],"mas de 300")
orden=["hasta 10","11 a 50","51 a 100","101 a 300","mas de 300"]
a=v.groupby(["rama_ciiu_rev2","t"])[["remuneracion_total","valor_agregado","personal_total","personal_remunerado","sueldos_salarios"]].sum()
a["part"]=a.remuneracion_total/a.valor_agregado; a["part_imp"]=(a.remuneracion_total/a.personal_remunerado)*a.personal_total/a.valor_agregado
tot=v.groupby("t")[["remuneracion_total","valor_agregado","personal_total","personal_remunerado"]].sum().reindex(orden)
N=pd.DataFrame({"participacion_bruta":tot.remuneracion_total/tot.valor_agregado,"participacion_con_imputacion":(tot.remuneracion_total/tot.personal_remunerado)*tot.personal_total/tot.valor_agregado,
                "remunerados_sobre_ocupados":tot.personal_remunerado/tot.personal_total,"personal_miles":tot.personal_total/1000})
# ramas que tienen las cuatro clases de 11 y mas: comparacion a igual conjunto de ramas
p=a.part.unstack("t"); comp=p.dropna(subset=["11 a 50","51 a 100","101 a 300","mas de 300"]); peso=v.groupby("rama_ciiu_rev2").personal_total.sum().reindex(comp.index)
N["participacion_mismas_ramas"]=[np.average(comp[c].dropna(),weights=peso[comp[c].notna()]) if c in comp else np.nan for c in orden]
print(f"\nParticipacion de la remuneracion en el valor agregado por tamanio, 1973 (filas controladas). Ultima columna: promedio de las {len(comp)} ramas que tienen las cuatro clases de 11 y mas, ponderado por el personal de la rama")
print(N.round(3).to_string())
T.round(4).to_csv(f"{out}/participacion_del_salario_elasticidades_1973.csv",index=False); N.round(4).to_csv(f"{out}/participacion_del_salario_por_tamanio_1973.csv",index_label="tamanio")
