# La brecha por tamanio, el capital por ocupado y la dependencia de financiamiento externo.
# 1. 1973, rama a cinco digitos por escala de ocupacion (CNE 1974, cuadro 1 l, filas controladas): cuanto de la elasticidad del valor agregado
#    por ocupado al tamanio queda al descontar la fuerza motriz por ocupado y el salario por remunerado.
# 2. La misma elasticidad, rama por rama, contra la dependencia de financiamiento externo de Rajan y Zingales (1996/1998), tabla 1
#    (medida con empresas de Estados Unidos; clasificacion CIIU Rev. 2, la misma del censo).
# 3. 1984, division por tamanio (CNE 1985, cuadro 6): lo mismo que en 1 con nueve divisiones.
# Uso: python capital_y_financiamiento_por_tamanio.py cne1974_cuadro1l_escalas_controladas.csv cne1985_cuadro6_division_tamanio.csv salida
import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
f74, f85, out = sys.argv[1:4]
pd.set_option("display.width",250); pd.set_option("display.max_columns",40); pd.set_option("display.max_rows",200)

# Rajan y Zingales, tabla 1 (NBER Working Paper 5758, pags. 35-36): financiamiento externo (todas, maduras, jovenes) e inversion (gasto de capital / activo fijo neto)
RZ = {311:("Alimentos",0.14,-0.05,0.66,0.26), 313:("Bebidas",0.08,-0.15,0.63,0.26), 314:("Tabaco",-0.45,-0.38,np.nan,0.23), 321:("Textiles",0.40,0.14,0.66,0.25),
      3211:("Hilanderia",-0.09,np.nan,np.nan,0.16), 322:("Confecciones",0.03,-0.02,0.27,0.31), 323:("Cuero",-0.14,-1.33,np.nan,0.21), 324:("Calzado",-0.08,-0.57,0.65,0.25),
      331:("Madera",0.28,0.25,0.34,0.26), 332:("Muebles",0.24,0.33,0.68,0.25), 341:("Papel y productos",0.18,0.10,0.57,0.24), 3411:("Pasta y papel",0.15,0.13,0.22,0.20),
      342:("Imprenta",0.20,0.14,0.60,0.39), 3511:("Quimicos basicos",0.25,0.08,0.79,0.30), 3513:("Resinas sinteticas",0.16,-0.23,0.79,0.30), 352:("Otros quimicos",0.22,-0.18,1.35,0.31),
      3522:("Medicamentos",1.49,0.03,2.06,0.44), 353:("Refinerias",0.04,-0.02,0.85,0.22), 354:("Derivados del petroleo y carbon",0.33,0.16,-0.26,0.23), 355:("Caucho",0.23,-0.12,0.50,0.28),
      356:("Plasticos",1.14,np.nan,1.14,0.44), 361:("Loza y porcelana",-0.15,np.nan,np.nan,0.20), 362:("Vidrio",0.53,0.03,1.52,0.28), 369:("Otros minerales no metalicos",0.06,0.15,-0.03,0.21),
      371:("Hierro y acero",0.09,0.09,0.26,0.18), 372:("Metales no ferrosos",0.01,0.07,0.46,0.22), 381:("Productos metalicos",0.24,0.04,0.87,0.29), 382:("Maquinaria",0.45,0.22,0.75,0.29),
      3825:("Maquinas de oficina",1.06,0.26,1.16,0.60), 383:("Maquinaria electrica",0.77,0.23,1.22,0.38), 3832:("Radio y comunicaciones",1.04,0.39,1.35,0.42), 384:("Equipo de transporte",0.31,0.16,0.58,0.31),
      3841:("Astilleros",0.46,0.04,1.05,0.43), 3843:("Automotores",0.39,0.11,0.76,0.32), 385:("Instrumentos",0.96,0.19,1.63,0.45), 390:("Otras industrias",0.47,-0.05,0.80,0.37)}
rz = pd.DataFrame(RZ, index=["sector","fin_ext","fin_ext_maduras","fin_ext_jovenes","inversion"]).T
for c in ("fin_ext","fin_ext_maduras","fin_ext_jovenes","inversion"): rz[c]=rz[c].astype(float)
def sector_rz(r4):
    if r4 in RZ: return r4
    r3=r4//10
    if r3==312: return 311
    if r3==351: return np.nan            # 3512 (abonos y plaguicidas) no figura en la tabla
    return r3 if r3 in RZ else np.nan

e=pd.read_csv(f74); v=e[e.verificada&(e.valor_agregado>0)&(e.personal_total>0)].copy()
v["r4"]=v.rama_ciiu_rev2//10; v["ly"]=np.log(v.valor_agregado/v.personal_total); v["ls"]=np.log(v.personal_total/v.establecimientos)
v["lk"]=np.where(v.fuerza_motriz_hp>0,np.log(v.fuerza_motriz_hp.where(v.fuerza_motriz_hp>0)/v.personal_total),np.nan)
okw=(v.personal_remunerado>0)&(v.sueldos_salarios>0)
v["lw"]=np.where(okw,np.log(v.sueldos_salarios.where(okw)/v.personal_remunerado.where(okw)),np.nan)
v["srz"]=[sector_rz(r) for r in v.r4]; v["fin_ext"]=v.srz.map(rz.fin_ext); v["inversion"]=v.srz.map(rz.inversion); v["fin_ext_maduras"]=v.srz.map(rz.fin_ext_maduras)
v=v[~v.r4.isin([3530,3140])]          # sin refinacion de petroleo ni tabaco, como en el paper
print(f"Filas controladas (sin tabaco ni refinacion): {len(v)}; ramas a 5 digitos: {v.rama_ciiu_rev2.nunique()}; con fuerza motriz: {int(v.lk.notna().sum())}; con salario: {int(v.lw.notna().sum())}; con sector de Rajan y Zingales: {int(v.fin_ext.notna().sum())}")

def mcp_ef(d,dep,xs,grupo,cl,reps=0,j=0,seed=20261205):
    """Minimos cuadrados ponderados por personal con efectos fijos de 'grupo'; errores agrupados por 'cl'. Devuelve coeficientes, errores, n, G y, si reps>0, el valor p por signos del coeficiente j."""
    s=d.dropna(subset=[dep]+xs+[cl]).copy(); s=s[s.groupby(grupo)[dep].transform("size")>=2]
    w=s.personal_total.values.astype(float)
    def dm(col):
        x=s[col].values.astype(float); m=pd.Series(x*w).groupby(s[grupo].values).transform("sum").values/pd.Series(w).groupby(s[grupo].values).transform("sum").values; return (x-m)*np.sqrt(w)
    y=dm(dep); X=np.column_stack([dm(x) for x in xs]); g=s[cl].values; gs=np.unique(g); idx=np.searchsorted(gs,g); G=len(gs); n=len(s); k=X.shape[1]+s[grupo].nunique()
    pan=np.linalg.inv(X.T@X); b=pan@X.T@y; u=y-X@b
    def ee_de(U,B=None):
        meat=np.zeros((U.shape[0],X.shape[1],X.shape[1]))
        for c in range(G):
            sc=U[:,idx==c]@X[idx==c]; meat+=sc[:,:,None]*sc[:,None,:]
        return np.sqrt(np.einsum("ab,rbc,cd->rad",pan,meat,pan)[:,np.arange(X.shape[1]),np.arange(X.shape[1])]*(G/(G-1))*((n-1)/(n-k)))
    ee=ee_de(u[None,:])[0]; p=np.nan
    if reps:
        Xr=np.delete(X,j,axis=1); fr=(Xr@np.linalg.lstsq(Xr,y,rcond=None)[0]) if Xr.shape[1] else np.zeros(n); ur=y-fr
        W=np.random.default_rng(seed).choice([-1.0,1.0],size=(reps,G)); Y=fr[None,:]+ur[None,:]*W[:,idx]; B=Y@X@pan; ts=B[:,j]/ee_de(Y-B@X.T)[:,j]
        p=float(np.mean(np.abs(ts)>=abs(b[j]/ee[j])-1e-9))
    return b,ee,n,G,p

# ---------------------------------------------------------------------------------------------------------------------
print("\n1. 1973: elasticidad al tamanio dentro de la rama (efectos fijos de rama a 5 digitos, ponderado por personal, errores agrupados por rama)")
F=[]
for muestra,d in (("todas las escalas",v),("solo 11 ocupados y mas",v[v.codigo_escala>=5])):
    base=d.dropna(subset=["lk"]); basew=d.dropna(subset=["lk","lw"])
    for et,dd,dep,xs in (("valor agregado por ocupado sobre tamanio",base,"ly",["ls"]),("fuerza motriz por ocupado sobre tamanio",base,"lk",["ls"]),
                         ("valor agregado por ocupado sobre tamanio y fuerza motriz",base,"ly",["ls","lk"]),
                         ("salario por remunerado sobre tamanio",basew,"lw",["ls"]),("valor agregado por ocupado sobre tamanio (muestra con salario)",basew,"ly",["ls"]),
                         ("valor agregado por ocupado sobre tamanio, fuerza motriz y salario",basew,"ly",["ls","lk","lw"])):
        b,ee,n,G,_=mcp_ef(dd,dep,xs,"rama_ciiu_rev2","rama_ciiu_rev2"); fila=dict(muestra=muestra,regresion=et,filas=n,ramas=G)
        for x,bb,e_ in zip(xs,b,ee): fila[f"coef_{x}"]=bb; fila[f"ee_{x}"]=e_
        F.append(fila)
T1=pd.DataFrame(F); print(T1.round(3).to_string(index=False))
for muestra in ("todas las escalas","solo 11 ocupados y mas"):
    t=T1[T1.muestra==muestra].set_index("regresion"); a=t.loc["valor agregado por ocupado sobre tamanio","coef_ls"]; c=t.loc["valor agregado por ocupado sobre tamanio y fuerza motriz","coef_ls"]
    a2=t.loc["valor agregado por ocupado sobre tamanio (muestra con salario)","coef_ls"]; c2=t.loc["valor agregado por ocupado sobre tamanio, fuerza motriz y salario","coef_ls"]
    print(f"  {muestra}: la fuerza motriz por ocupado absorbe {100*(1-c/a):.0f} % de la elasticidad; fuerza motriz y salario juntos, {100*(1-c2/a2):.0f} %")

# ---------------------------------------------------------------------------------------------------------------------
print("\n2. Dependencia de financiamiento externo (Rajan y Zingales) y brecha por tamanio de 1973")
def pend(g,dep):
    g=g.dropna(subset=[dep])
    if len(g)<3 or g.ls.max()-g.ls.min()<np.log(8): return np.nan
    w=g.personal_total/g.personal_total.sum(); mx=(w*g.ls).sum(); my=(w*g[dep]).sum(); return (w*(g.ls-mx)*(g[dep]-my)).sum()/(w*(g.ls-mx)**2).sum()
R=pd.DataFrame({"pend_va":v.groupby("rama_ciiu_rev2").apply(lambda g: pend(g,"ly")),"pend_hp":v.groupby("rama_ciiu_rev2").apply(lambda g: pend(g,"lk")),
                "pend_salario":v[v.codigo_escala>=5].groupby("rama_ciiu_rev2").apply(lambda g: pend(g,"lw")),"personal":v.groupby("rama_ciiu_rev2").personal_total.sum(),
                "srz":v.groupby("rama_ciiu_rev2").srz.first()})
R["hp_por_ocupado"]=v.groupby("rama_ciiu_rev2").apply(lambda g: g.fuerza_motriz_hp.sum()/g.personal_total.sum())
for c in ("fin_ext","fin_ext_maduras","fin_ext_jovenes","inversion"): R[c]=R.srz.map(rz[c])
R["sector_rz"]=R.srz.map(rz.sector)
Q=R.dropna(subset=["pend_va","fin_ext"]); print(f"Ramas con pendiente y sector de Rajan y Zingales: {len(Q)} en {Q.srz.nunique()} sectores")
def entre_ramas(dep,x,pond=False,reps=9999,seed=20261205):
    q=R.dropna(subset=[dep,x]); y=q[dep].values; X=np.column_stack([np.ones(len(q)),q[x].values]); w=np.sqrt(q.personal.values) if pond else np.ones(len(q)); Xw=X*w[:,None]; yw=y*w
    g=q.srz.values; gs=np.unique(g); idx=np.searchsorted(gs,g); G=len(gs); n,k=X.shape; pan=np.linalg.inv(Xw.T@Xw); b=pan@Xw.T@yw
    def ee_de(U):
        meat=np.zeros((U.shape[0],k,k))
        for c in range(G):
            sc=U[:,idx==c]@Xw[idx==c]; meat+=sc[:,:,None]*sc[:,None,:]
        return np.sqrt(np.einsum("ab,rbc,cd->rad",pan,meat,pan)[:,1,1]*(G/(G-1))*((n-1)/(n-k)))
    ee=ee_de((yw-Xw@b)[None,:])[0]; fr=np.full(n,(w*yw).sum()/(w*w).sum())*w; ur=yw-fr
    W=np.random.default_rng(seed).choice([-1.0,1.0],size=(reps,G)); Y=fr[None,:]+ur[None,:]*W[:,idx]; B=Y@Xw@pan; ts=B[:,1]/ee_de(Y-B@Xw.T)
    return dict(dependiente=dep,explicativa=x,ponderado=pond,ramas=n,sectores=G,coef=b[1],ee=ee,p=float(np.mean(np.abs(ts)>=abs(b[1]/ee)-1e-9)),rangos=q[dep].rank().corr(q[x].rank()))
F2=[entre_ramas("pend_va","fin_ext"),entre_ramas("pend_va","fin_ext",True),entre_ramas("pend_va","fin_ext_maduras"),entre_ramas("pend_va","fin_ext_jovenes"),entre_ramas("pend_va","inversion"),
    entre_ramas("pend_hp","fin_ext"),entre_ramas("pend_hp","inversion"),entre_ramas("pend_salario","fin_ext")]
R["sin_med"]=R.fin_ext.where(~R.srz.isin([3522,356,3825,3832]))        # sin los cuatro sectores de dependencia mayor que 1
F2.append(entre_ramas("pend_va","sin_med"))
T2=pd.DataFrame(F2); print("Regresiones entre ramas (errores agrupados por sector de Rajan y Zingales; p por prueba de signos por sector, 9.999 sorteos, semilla 20261205)")
print(T2.round(3).to_string(index=False))
v["ls_fin"]=v.ls*v.fin_ext; v["ls_inv"]=v.ls*v.inversion; v["lk_fin"]=v.lk*v.fin_ext
print("\nInteraccion en el panel de escalas (efectos fijos de rama, ponderado por personal, errores agrupados por sector de Rajan y Zingales)")
F3=[]
for et,dep,xs,j in (("valor agregado por ocupado: tamanio x financiamiento externo","ly",["ls","ls_fin"],1),("valor agregado por ocupado: tamanio x inversion","ly",["ls","ls_inv"],1),
                    ("fuerza motriz por ocupado: tamanio x financiamiento externo","lk",["ls","ls_fin"],1),
                    ("valor agregado por ocupado, con fuerza motriz: tamanio x financiamiento externo","ly",["ls","ls_fin","lk"],1)):
    b,ee,n,G,p=mcp_ef(v.dropna(subset=["fin_ext","lk"]),dep,xs,"rama_ciiu_rev2","srz",reps=9999,j=j); F3.append(dict(regresion=et,filas=n,sectores=G,coef_tamanio=b[0],ee_tamanio=ee[0],coef_interaccion=b[1],ee_interaccion=ee[1],p_interaccion=p))
T3=pd.DataFrame(F3); print(T3.round(3).to_string(index=False))
S=R.dropna(subset=["pend_va","fin_ext"]).groupby("srz").apply(lambda g: pd.Series(dict(sector=g.sector_rz.iloc[0],ramas=len(g),personal=g.personal.sum(),fin_ext=g.fin_ext.iloc[0],inversion=g.inversion.iloc[0],
            pend_va=np.average(g.pend_va,weights=g.personal),pend_hp=np.average(g.pend_hp.fillna(g.pend_hp.mean()),weights=g.personal) if g.pend_hp.notna().any() else np.nan)))
S=S.sort_values("fin_ext"); print("\nPor sector de Rajan y Zingales (pendientes promedio ponderadas por personal), ordenado por dependencia de financiamiento externo"); print(S.round(2).to_string())
rng=np.random.default_rng(20261205)
def rangos(x,y):
    q=S.dropna(subset=[x,y]); xr=q[x].astype(float).rank().values; yr=q[y].astype(float).rank().values; m=len(xr); r=np.corrcoef(xr,yr)[0,1]; P=np.array([rng.permutation(yr) for _ in range(20000)]); xz=(xr-xr.mean())/xr.std()
    return r,float(np.mean(np.abs(((P-P.mean(1,keepdims=True))/P.std(1,keepdims=True))@xz/m)>=abs(r)-1e-12)),m
K=[]
for x in ("fin_ext","inversion"):
    for y in ("pend_va","pend_hp"):
        r,p,m=rangos(x,y); K.append(dict(explicativa=x,variable=y,correlacion_de_rangos=r,p=p,sectores=m)); print(f"  rangos entre sectores, {y} con {x}: {r:.2f} (p = {p:.2f}, n = {m})")

# ---------------------------------------------------------------------------------------------------------------------
print("\n3. 1984: division por tamanio (efectos fijos de division, ponderado por personal, errores agrupados por division; solo 9 grupos)")
b85=pd.read_csv(f85); b85=b85[b85.escala>0].copy(); b85["ly"]=np.log(b85.valor_agregado_censal/b85.personal_total); b85["ls"]=np.log(b85.personal_total/b85.establecimientos)
b85["lk"]=np.log(b85.fuerza_motriz_hp/b85.personal_total); b85["lw"]=np.log(b85.remuneracion/b85.personal_total)
F4=[]
for muestra,d in (("los cinco tamanios",b85),("solo 11 ocupados y mas",b85[b85.escala>=3])):
    for et,dep,xs in (("valor agregado por ocupado sobre tamanio","ly",["ls"]),("fuerza motriz por ocupado sobre tamanio","lk",["ls"]),("valor agregado por ocupado sobre tamanio y fuerza motriz","ly",["ls","lk"])):
        b,ee,n,G,_=mcp_ef(d,dep,xs,"division","division"); fila=dict(muestra=muestra,regresion=et,celdas=n)
        for x,bb,e_ in zip(xs,b,ee): fila[f"coef_{x}"]=bb; fila[f"ee_{x}"]=e_
        F4.append(fila)
T4=pd.DataFrame(F4); print(T4.round(3).to_string(index=False))
hp=b85.groupby("escala").apply(lambda g: g.fuerza_motriz_hp.sum()/g.personal_total.sum()); print("Fuerza motriz por ocupado relativa, 1984 (cinco tamanios):",(hp/(b85.fuerza_motriz_hp.sum()/b85.personal_total.sum())).round(2).tolist(),"(nota del proyecto: 0,64 / 0,55 / 0,69 / 0,88 / 1,40)")

rz.to_csv(f"{out}/rajan_zingales_tabla1.csv",index_label="ciiu_rev2")
T1.round(4).to_csv(f"{out}/elasticidad_al_tamanio_y_capital_1973.csv",index=False); T2.round(4).to_csv(f"{out}/brecha_por_rama_y_financiamiento_externo.csv",index=False)
T3.round(4).to_csv(f"{out}/interaccion_tamanio_financiamiento_1973.csv",index=False); T4.round(4).to_csv(f"{out}/elasticidad_al_tamanio_y_capital_1984.csv",index=False)
R.round(4).to_csv(f"{out}/ramas_1973_pendientes_y_financiamiento.csv"); S.round(4).to_csv(f"{out}/sectores_rz_pendientes_1973.csv",index_label="ciiu_rev2")
pd.DataFrame(K).round(3).to_csv(f"{out}/correlaciones_sectores_financiamiento.csv",index=False)
