# 38. La marca de un tope de crecimiento en las dieciseis escalas de ocupacion del censo de 1974 (datos de 1973).
# Si los establecimientos sin acceso a equipo no pudieran pasar de cierto tamanio, deberia verse (a) un amontonamiento de establecimientos
# en esa escala y un faltante en las siguientes, y (b) un producto por ocupado alto para ese tamanio (establecimientos frenados).
# La cantidad de establecimientos por escala se toma del cuadro 3 i), que esta completo. No se usa la suma del cuadro 1 l) transcripto por rama:
# a esa transcripcion le faltan filas (la de 11 a 15 ocupados en 33 ramas), y con ella aparecia una muesca falsa en esa escala.
# Uso: python 38_escalas_finas_1973_marca_de_un_tope.py cne1974_cuadro1l_escalas_controladas.csv cne1974_cuadro3i_establecimientos_y_personal_por_escala.csv salida
import sys, os, numpy as np, pandas as pd
f, f3i, out = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 250)
LIM = {2: (1, 1), 3: (2, 5), 4: (6, 10), 5: (11, 15), 6: (16, 25), 7: (26, 35), 8: (36, 50), 9: (51, 75), 10: (76, 100), 11: (101, 200), 12: (201, 300), 13: (301, 500), 14: (501, 1000), 15: (1001, 3000), 16: (3001, 8000)}
e = pd.read_csv(f); e = e[e.codigo_escala.isin(LIM) & ~e.rama_ciiu_rev2.astype(str).str[:3].isin(["314", "353"])]
# (a) cantidad de establecimientos por escala: cuadro 3 i), total de la industria
n = pd.read_csv(f3i).set_index("codigo_escala").establecimientos; n = n[n.index.isin(LIM)]; D = pd.DataFrame({"establecimientos": n, "en_el_cuadro_1l_transcripto": e.groupby("codigo_escala").establecimientos.sum()})
D["desde"] = [LIM[k][0] for k in D.index]; D["hasta"] = [LIM[k][1] for k in D.index]; D["ancho_log"] = np.log(D.hasta + 0.5) - np.log(D.desde - 0.5); D["medio"] = np.sqrt((D.desde - 0.5) * (D.hasta + 0.5))
D["log_densidad"] = np.log(D.establecimientos / D.ancho_log); x = np.log(D.medio); b1, b0 = np.polyfit(x, D.log_densidad, 1); D["residuo_de_la_recta"] = D.log_densidad - (b0 + b1 * x)
D["pendiente_local"] = D.log_densidad.diff() / x.diff()
# establecimientos observados sobre los que predicen las dos escalas vecinas (interpolacion lineal en logaritmos)
ld, lx = D.log_densidad.values, x.values; oe = [np.nan] + [float(np.exp(ld[i] - (ld[i - 1] + (ld[i + 1] - ld[i - 1]) * (lx[i] - lx[i - 1]) / (lx[i + 1] - lx[i - 1])))) for i in range(1, len(D) - 1)] + [np.nan]; D["observado_sobre_esperado_con_vecinas"] = oe
print("(a) Densidad de establecimientos por tamanio (todas las ramas). Pendiente de la recta:", round(b1, 2)); print(D.round(2).to_string())
# (b) perfil del producto por ocupado, del salario y de la participacion del salario por escala, dentro de la rama
v = e[e.verificada & (e.valor_agregado > 0) & (e.personal_total > 0)].copy()
v["ly"] = np.log(v.valor_agregado / v.personal_total); v["lw"] = np.log(v.sueldos_salarios / v.personal_remunerado.where(v.personal_remunerado > 0)); v["lp"] = np.log(v.remuneracion_total / v.valor_agregado)
def perfil(dep, base=5):
    d = v.dropna(subset=[dep]); d = d[np.isfinite(d[dep])]; w = d.personal_total.values; g = d.rama_ciiu_rev2.values; ks = sorted(k for k in d.codigo_escala.unique() if k != base)
    X = np.column_stack([(d.codigo_escala.values == k).astype(float) for k in ks]); y = d[dep].values
    def dm(a):
        s = pd.DataFrame(a * w[:, None] if a.ndim > 1 else a * w).groupby(g).transform("sum").values; ws = pd.Series(w).groupby(g).transform("sum").values
        return a - (s / ws[:, None] if a.ndim > 1 else s[:, 0] / ws)
    Xd, yd = dm(X), dm(y); XtW = Xd.T * w; bt = np.linalg.solve(XtW @ Xd, XtW @ yd); u = yd - Xd @ bt; S = np.zeros((len(ks), len(ks)))
    for r in np.unique(g):
        q = (Xd[g == r] * (w[g == r] * u[g == r])[:, None]).sum(0); S += np.outer(q, q)
    V = np.linalg.inv(XtW @ Xd) @ S @ np.linalg.inv(XtW @ Xd); return pd.Series(bt, index=ks), pd.Series(np.sqrt(np.diag(V)), index=ks)
P = pd.DataFrame({"desde": [LIM[k][0] for k in LIM], "hasta": [LIM[k][1] for k in LIM]}, index=list(LIM))
for dep, nom in (("ly", "valor_agregado_por_ocupado"), ("lw", "salario_por_remunerado"), ("lp", "participacion_del_salario")):
    bt, ee = perfil(dep); P[nom] = bt; P["ee_" + nom] = ee
P.loc[5, ["valor_agregado_por_ocupado", "salario_por_remunerado", "participacion_del_salario"]] = 0.0
P["ramas"] = v.groupby("codigo_escala").rama_ciiu_rev2.nunique(); P["personal"] = v.groupby("codigo_escala").personal_total.sum()
print("\n(b) Perfil por escala dentro de la rama (logaritmos; escala de 11 a 15 = 0; efectos fijos de rama, ponderado por personal)"); print(P.round(3).to_string())
# en cuantas ramas el maximo del producto por ocupado esta en la escala mas grande observada
def donde(g):
    g = g.sort_values("codigo_escala"); g = g[g.codigo_escala >= 4]
    if len(g) < 4: return np.nan
    return g.codigo_escala.iloc[int(np.argmax(g.ly.values))] == g.codigo_escala.max()
m = v.groupby("rama_ciiu_rev2").apply(donde).dropna(); print("\nRamas con cuatro escalas o mas desde 6 ocupados:", len(m), "| el maximo del producto por ocupado esta en la escala mas grande en", int(m.sum()), f"({100 * m.mean():.0f} %)")
def escala_max(g):
    g = g[g.codigo_escala >= 4]
    return g.codigo_escala.iloc[int(np.argmax(g.ly.values))] if len(g) >= 4 else np.nan
print("Escala donde esta el maximo, ramas:", v.groupby("rama_ciiu_rev2").apply(escala_max).dropna().astype(int).value_counts().sort_index().to_dict())
D.round(4).to_csv(f"{out}/escalas_1973_densidad_de_establecimientos.csv"); P.round(4).to_csv(f"{out}/escalas_1973_perfil_dentro_de_la_rama.csv")
