import pandas as pd, numpy as np
CL=lambda e: 1 if e<=3 else 2 if e==4 else 3 if e<=8 else 4 if e<=10 else 5
# valor agregado: cuadro 2c (escala x agrupación)
A=pd.read_csv("c2c_escala_agrup.csv"); tot=A[A.agrup==0].set_index("escala")
a=A[(A.agrup!=0)].copy()
a=a[~((a.escala==1)&(a.va>1e7))]                      # fila del total nacional al comienzo del cuadro
print("VA: filas %d | sin división asignada: %d | suma %d | suma de totales por escala %d"%(len(a),a.division.isna().sum(),a.va.sum(),tot.va.sum()))
a=a[a.division.notna()].copy(); a["division"]=a.division.astype(int); a["cl"]=a.escala.map(CL)
a["imp"]=a.imp.fillna(0)
va=a.groupby(["division","cl"]).agg(va=("va","sum"),imp=("imp","sum"),rem=("rem_trab","sum")).reset_index()
# personal: cuadro 3e (división x escala), con el residuo de las escalas bajo secreto en la clase mayor
P=pd.read_csv("c3e_division_escala.csv")
i=P.index[(P.division==33)&(P.escala==3)]; P.loc[i,"fam"]=4271; P.loc[i,"pers"]=P.loc[i,["prop","fam","rem_prod","rem_noprod"]].sum(axis=1)   # dígito corregido por suma
t=P[P.escala==0].set_index("division"); p=P[P.escala>0].copy(); p["cl"]=p.escala.map(CL)
pe=p.groupby(["division","cl"]).agg(pers=("pers","sum"),estab=("estab","sum")).reset_index()
for d in t.index:
    res=t.loc[d,"pers"]-p[p.division==d].pers.sum()
    if res>0:
        j=pe.index[(pe.division==d)&(pe.cl==5)]; pe.loc[j,"pers"]+=res
        print(f"  división {d}: {int(res)} ocupados en escalas bajo secreto, asignados a la clase de más de 100")
M=va.merge(pe,on=["division","cl"],how="outer")
M["va_bruto"]=M.va+M.imp
print(M.pivot(index="division",columns="cl",values="pers").round(0).to_string())
print("personal total %d (nacional 1.525.221) | VA neto de impuestos internos %d (nacional 92.876.494)"%(M.pers.sum(),M.va.sum()))
M.to_csv("cne1974_division_clase.csv",index=False)
