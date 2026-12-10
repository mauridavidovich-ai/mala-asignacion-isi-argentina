# Salario y tamaño medio de planta entre grupos de industria (1935-1954) y entre ramas (1935, 1946, 1973).
# Uso: python 29_salarios_por_grupo_y_por_rama_1935_1973.py censos_grupos_de_industria_1935_1954.csv censo1935_cuadro3_rubros.csv
#        censo1946_cuadro3_ramas.csv cne1974_cuadro1l_escalas_controladas.csv salida
# Salario = sueldos y salarios pagados / (empleados + obreros). En todos los censos de 1935 a 1954 los sueldos incluyen
# lo pagado a trabajadores a domicilio (que no figuran en el personal), lo que infla el salario de las ramas de confección.
import sys, os, numpy as np, pandas as pd
fg, f35, f46, f73, out = sys.argv[1:6]; os.makedirs(out, exist_ok=True)

def reg(y, x, g, w):
    """Mínimos cuadrados (ponderados por w) de y sobre x con efectos fijos de g; error robusto HC1 del coeficiente de x."""
    D = pd.get_dummies(g).values.astype(float) if g is not None else np.ones((len(y), 1))
    X = np.column_stack([x, D]); W = np.diag(w); A = np.linalg.inv(X.T @ W @ X); b = A @ X.T @ W @ y; e = y - X @ b
    V = A @ (X.T @ W @ np.diag(e ** 2) @ W @ X) @ A * len(y) / (len(y) - X.shape[1]); return b[0], np.sqrt(V[0, 0])

def perm(dy, x, w, n=20000, seed=1):
    rng = np.random.default_rng(seed); b0 = abs(reg(dy, x, None, w)[0])
    return np.mean([abs(reg(dy, rng.permutation(x), None, w)[0]) >= b0 - 1e-12 for _ in range(n)])

# 1. Entre los 16 grupos de la industria manufacturera, 1935-1954
d = pd.read_csv(fg); tot = d[d.grupo == "manufactureras"].set_index("anio").sort_index()
print("Salario por remunerado, industria manufacturera (m$n corrientes):", (tot.sueldos_y_salarios * 1000 / (tot.empleados + tot.obreros)).round(0).to_dict())
d = d[~d.grupo.isin(["manufactureras", "electricidad y gas"])].copy(); d["rem"] = d.empleados + d.obreros
d["w"] = d.sueldos_y_salarios * 1000 / d.rem; d["tam"] = d.obreros / d.establecimientos
P, T, N = (d.pivot(index="grupo", columns="anio", values=c) for c in ("w", "tam", "rem")); anios = sorted(P.columns); filas = []
for sin_conf in (False, True):
    idx = [g for g in P.index if not (sin_conf and g == "confecciones")]; x = np.log(T.loc[idx, 1937]).values
    for pond in (True, False):
        w = N.loc[idx, 1937].values.astype(float) if pond else np.ones(len(idx))
        for a in anios:
            b, se = reg(np.log(P.loc[idx, a]).values, x, None, w); r = dict(muestra="sin confecciones" if sin_conf else "16 grupos", ponderado=pond, anio=a, elasticidad=b, ee=se)
            if a != 1943:
                dy = (np.log(P.loc[idx, a]) - np.log(P.loc[idx, 1943])).values; r["cambio_desde_1943"], r["ee_cambio"] = reg(dy, x, None, w); r["p_permutacion"] = perm(dy, x, w)
            filas.append(r)
G = pd.DataFrame(filas).round(3); G.to_csv(f"{out}/elasticidad_entre_grupos_1935_1954.csv", index=False)
print("\nElasticidad del salario del grupo al tamaño medio del grupo en 1937 (obreros por establecimiento)"); print(G.to_string(index=False))

# 2. Entre ramas, 1935, 1946 y 1973. Tamaño = remunerados por establecimiento
CONF = r"(?i)ropa|camisa|corbata|sombrero|gorra|faja|sobretodo|bordado|lencer|modist|sastrer|tiendas|medias|pañuelo|p afí"
a = pd.read_csv(f35); a = a[~a.grupo.isin(["fabricas de electricidad", "empresas de construccion", "yacimientos, canteras y minas"]) & ~a.nombre.str.contains("Estado|penales|Pesca")]
a = a[(a.obreros > 0) & (a.salarios_obreros > 0)].copy(); a["rem"] = a.empleados + a.obreros; a["w"] = (a.sueldos_empleados + a.salarios_obreros) / a.rem; a["conf"] = a.nombre.str.contains(CONF)
b = pd.read_csv(f46); b = b[(b.obreros > 0) & (b.sueldos > 0)].copy(); b["rem"] = b.empleados + b.obreros; b["w"] = b.sueldos * 1000 / b.rem; b["conf"] = b.grupo.eq("confecciones")
e = pd.read_csv(f73); e = e[e.con_datos]; comp = e.groupby("rama_ciiu_rev2").verificada.all()
def agrega(x):
    c = x.groupby("rama_ciiu_rev2")[["establecimientos", "personal_remunerado", "sueldos_salarios"]].sum(); c = c[(c.personal_remunerado > 0) & (c.sueldos_salarios > 0)].copy()
    c["rem"] = c.personal_remunerado; c["w"] = c.sueldos_salarios / c.rem; c["grupo"] = (c.index // 1000).astype(str); c["conf"] = c.index // 10 == 3220; return c.reset_index()
filas = []
for anio, x, et in ((1935, a, "rubros"), (1946, b, "ramas"), (1973, agrega(e[e.rama_ciiu_rev2.isin(comp[comp].index)]), "ramas con todas las filas controladas"), (1973, agrega(e[e.verificada]), "ramas, filas controladas")):
    x = x.copy(); x["tam"] = x.rem / x.establecimientos
    for m, z in (("todas", x), ("sin confección", x[~x.conf])):
        for fe in (True, False):
            for pond in (True, False):
                bb, se = reg(np.log(z.w).values, np.log(z.tam).values, z.grupo if fe else None, z.rem.values.astype(float) if pond else np.ones(len(z)))
                filas.append(dict(anio=anio, unidad=et, muestra=m, efectos_fijos_de_grupo=fe, ponderado=pond, elasticidad=round(bb, 3), ee=round(se, 3), n=len(z)))
R = pd.DataFrame(filas); R.to_csv(f"{out}/elasticidad_entre_ramas_1935_1946_1973.csv", index=False)
print("\nElasticidad del salario de la rama al tamaño medio de la rama (remunerados por establecimiento)"); print(R.to_string(index=False))
