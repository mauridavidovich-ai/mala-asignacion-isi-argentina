import pandas as pd, numpy as np
F=pd.read_csv("cne1985_cuadro6_division_escala_bruto.csv")
# Celdas corregidas leyendo la imagen de la página (cada bloque suma su total)
MAN={(31,"hp"):{3:383956},(31,"remun"):{5:67908659},
(32,"prod"):[521658044,23295790,25851503,120803383,68239601,283467767],
(33,"prod"):[72456731,16036593,9980684,26016887,8177666,12244901],
(35,"hp"):[1390268,56055,53746,218030,132531,929906],(35,"pers"):[146836,8511,9766,36838,18316,73405],
(35,"remun"):[73664177,1759909,1997814,12627381,8593246,48685827],
(36,"pers"):[86558,20004,7568,17082,7911,33993],(36,"remun"):[27888081,1006766,1136891,4533836,2904326,18306262],
(36,"prod"):[128855447,7832214,4734924,20574246,12466727,83247336],
(37,"pers"):[50334,424,790,4607,2897,41616],
(38,"pers"):[362439,39976,32823,97373,39079,153188],(38,"prod"):[888346904,38617255,38379020,162770849,88124507,560455273],
(35,"estab"):[6556,3064,1270,1695,265,262],(37,"estab"):[536,146,101,196,43,50],
(37,"remun"):[35325358,99894,176274,1641121,1394217,32013852],(38,"remun"):[161320063,4482185,7278219,31888567,17472121,100198971],
(39,"estab"):[1668,1251,218,173,20,6],(39,"hp"):[23376,5271,3149,7960,3484,3512],(39,"pers"):[10073,2807,1639,3339,1347,941],
(39,"remun"):[2263637,185869,277977,818596,432201,548994],(39,"pagos"):[228687,38813,11064,78097,41422,59291],
(39,"insumos"):[4467136,978680,583736,1621031,642218,641471],(39,"prod"):[12203232,2212345,1444338,4229408,1954951,2362190]}
F["corregido_a_mano"]=""
for (dv,nm),v in MAN.items():
    idx=F.index[F.division==dv]
    items=v.items() if isinstance(v,dict) else enumerate(v)
    for k,x in items:
        if F.loc[idx[k],nm]!=x: F.loc[idx[k],"corregido_a_mano"]+=nm+" "
        F.loc[idx[k],nm]=x
    F.loc[idx,"ok_"+nm]=True
NEC=["estab","hp","pers","remun","pagos","insumos","prod"]
ok=True
for dv,g in F.groupby("division"):
    for nm in NEC:
        d=g[nm].iloc[0]-g[nm].iloc[1:].sum()
        if abs(d)>2: print("NO CIERRA",dv,nm,d); ok=False
print("todas las divisiones cierran en las variables necesarias:",ok)
TG=dict(estab=109376,hp=9971105,pers=1381805,remun=516571557,pagos=54301506,insumos=1763239738,prod=4135803677)
t=F[F.escala==0]
for nm in NEC: print(f"  {nm}: suma de divisiones {int(t[nm].sum())} | TOTAL GENERAL {TG[nm]} | dif {int(t[nm].sum())-TG[nm]}")
F["va"]=F["prod"]-F.insumos-F.pagos
lab={0:"Total de la división",1:"0 a 5",2:"6 a 10",3:"11 a 50",4:"51 a 100",5:"Más de 100"}
o=F[["division","escala"]].copy(); o["escala_ocupacion"]=o.escala.map(lab)
ren=dict(estab="establecimientos",hp="fuerza_motriz_hp",pers="personal_total",remun="remuneracion",pagos="pagos_a_terceros",insumos="materias_primas_combustibles_energia",prod="valor_produccion",va="valor_agregado_censal")
for a,b in ren.items(): o[b]=F[a].astype("int64")
o["celdas_corregidas_a_mano"]=F.corregido_a_mano.str.strip()
o.to_csv("cne1985_cuadro6_division_escala.csv",index=False)
print(o[o.escala==0][["division","establecimientos","personal_total","valor_agregado_censal"]].to_string(index=False))
print("celdas corregidas a mano:",int((o.celdas_corregidas_a_mano!="").sum()),"filas de",len(o))
