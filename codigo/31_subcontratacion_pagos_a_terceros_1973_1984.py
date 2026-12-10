# Contrastes de la hipótesis de integración externa de los establecimientos chicos (Argentina, 1973 y 1984; Estados Unidos, 1972).
# Uso: python integracion_externa_contrastes.py carpeta_de_datos archivo_eeuu_1972 salida
import sys, os, numpy as np, pandas as pd
dat, us_path, out = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(out, exist_ok=True)
pd.set_option("display.width", 250)

def wls(y, X, w, nombres):
    """Mínimos cuadrados ponderados con errores robustos HC1."""
    y, X, w = np.asarray(y, float), np.asarray(X, float), np.asarray(w, float)
    Xw = X * np.sqrt(w)[:, None]; yw = y * np.sqrt(w)
    b = np.linalg.lstsq(Xw, yw, rcond=None)[0]; e = yw - Xw @ b
    n, k = X.shape; XtXi = np.linalg.pinv(Xw.T @ Xw)
    V = XtXi @ (Xw.T * e ** 2) @ Xw @ XtXi * n / (n - k)
    return pd.DataFrame({"coef": b, "ee": np.sqrt(np.diag(V))}, index=nombres), n

def dummies(s):
    d = pd.get_dummies(s, drop_first=True).astype(float); return d.values, [f"ef_{c}" for c in d.columns]

def spearman(a, b):
    return pd.Series(a).rank().corr(pd.Series(b).rank())

# ---------- 1. Entre ramas, 1973 (CNE 1974, cuadro 1 l), filas controladas ----------
q = pd.read_csv(f"{dat}/cne1974_cuadro1l_escalas_controladas.csv")
q = q[q.con_datos & (q.personal_total > 0) & (q.valor_agregado > 0) & (q.produccion > 0) & (q.establecimientos > 0)].copy()
q["estrato"] = pd.cut(q.codigo_escala, [0, 4, 10, 16], labels=["chico", "medio", "grande"])   # hasta 10; 11 a 100; más de 100
q["div"] = q.rama_ciiu_rev2.astype(str).str[:2]; q["agr"] = q.rama_ciiu_rev2.astype(str).str[:3]
q["sal"] = q.sueldos_salarios / q.personal_remunerado.where(q.personal_remunerado > 0)
def por_unidad(df, clave):
    filas = []
    for k, g in df.groupby(clave):
        r = {clave: k, "div": g["div"].iloc[0], "personal": g.personal_total.sum(), "tam_medio": g.personal_total.sum() / g.establecimientos.sum(),
             "pagos_pct": 100 * g.pagos_a_terceros.sum() / g.produccion.sum(), "va_vbp": g.valor_agregado.sum() / g.produccion.sum()}
        for e in ["chico", "medio", "grande"]:
            h = g[g.estrato == e]
            if len(h) and h.personal_total.sum() > 0:
                r[f"vapo_{e}"] = h.valor_agregado.sum() / h.personal_total.sum(); r[f"pers_{e}"] = h.personal_total.sum()
                r[f"pagos_pct_{e}"] = 100 * h.pagos_a_terceros.sum() / h.produccion.sum()
                hr = h[h.personal_remunerado > 0]; r[f"sal_{e}"] = hr.sueldos_salarios.sum() / hr.personal_remunerado.sum() if len(hr) else np.nan
        # pendiente dentro de la unidad: log del valor agregado por ocupado sobre log del tamaño medio de la escala
        g2 = g.groupby("codigo_escala").agg(va=("valor_agregado", "sum"), p=("personal_total", "sum"), e=("establecimientos", "sum"))
        if len(g2) >= 3:
            x = np.log(g2.p / g2.e); y = np.log(g2.va / g2.p); w = g2.p
            r["pendiente"] = np.cov(x, y, aweights=w)[0, 1] / np.cov(x, x, aweights=w)[0, 1]
        filas.append(r)
    u = pd.DataFrame(filas)
    u["brecha"] = np.log(u.vapo_grande / u.vapo_chico); u["brecha_sal"] = np.log(u.sal_grande / u.sal_chico)
    u["part_chico"] = 100 * u.pers_chico / u.personal
    return u
R = por_unidad(q, "rama_ciiu_rev2"); A = por_unidad(q, "agr")
print("Ramas con datos:", len(R), "| con estrato chico y grande:", R.brecha.notna().sum(), "| agrupaciones:", len(A), "con ambos:", A.brecha.notna().sum())
res = []
def corre(u, nombre, y, x, controles=(), ef=True):
    d = u.dropna(subset=[y, x] + list(controles)).copy()
    X = [np.ones(len(d)), d[x].values] + [d[c].values for c in controles]; nom = ["const", x] + list(controles)
    if ef:
        D, nd = dummies(d["div"]); X = np.column_stack(X + [D]); nom += nd
    else: X = np.column_stack(X)
    t, n = wls(d[y], X, d.personal, nom)
    res.append(dict(muestra=nombre, y=y, x=x, controles="+".join(controles) or "-", ef_division=ef, n=n, coef=t.coef[x], ee=t.ee[x], t=t.coef[x] / t.ee[x], spearman=spearman(d[y], d[x])))
R["ltam"] = np.log(R.tam_medio); A["ltam"] = np.log(A.tam_medio)
for u, nm in ((R, "ramas"), (A, "agrupaciones")):
    for y in ("brecha", "pendiente"):
        for x in ("pagos_pct_grande", "pagos_pct"):
            corre(u, nm, y, x, ef=False); corre(u, nm, y, x, ("ltam",), ef=(nm == "ramas"))
    # ¿la brecha salarial por tamaño empuja a tercerizar?
    corre(u, nm, "pagos_pct_grande", "brecha_sal", ef=False); corre(u, nm, "pagos_pct_grande", "brecha_sal", ("ltam",), ef=(nm == "ramas"))
    # ¿hay más empleo en talleres donde la planta grande compra más a terceros?
    corre(u, nm, "part_chico", "pagos_pct_grande", ("ltam",), ef=(nm == "ramas"))
T1 = pd.DataFrame(res); print("\n1. Entre ramas y entre agrupaciones, 1973 (ponderado por personal, errores HC1)"); print(T1.round(3).to_string(index=False))
T1.round(4).to_csv(f"{out}/integracion_externa_regresiones_1973.csv", index=False)
# cuartiles de ramas según la compra a terceros de la planta grande
d = R.dropna(subset=["brecha", "pagos_pct_grande"]).copy(); d["cuartil"] = pd.qcut(d.pagos_pct_grande.rank(method="first"), 4, labels=[1, 2, 3, 4])
def pm(g, c): return np.average(g[c], weights=g.personal)
C = d.groupby("cuartil", observed=True).apply(lambda g: pd.Series({"ramas": len(g), "personal": g.personal.sum(), "pagos_pct_grande": pm(g, "pagos_pct_grande"),
      "va_chico_sobre_grande": np.exp(-pm(g, "brecha")), "pendiente": pm(g.dropna(subset=["pendiente"]), "pendiente"), "sal_chico_sobre_grande": np.exp(-pm(g.dropna(subset=["brecha_sal"]), "brecha_sal")),
      "part_chico_pct": pm(g, "part_chico")}))
print("\nCuartiles de ramas según pagos a terceros de la planta grande (% de su producción)"); print(C.round(3).to_string())
C.round(4).to_csv(f"{out}/integracion_externa_cuartiles_1973.csv")
R.round(4).to_csv(f"{out}/integracion_externa_ramas_1973.csv", index=False)

# ---------- 2. Integración vertical: valor agregado sobre valor de producción por tamaño, Argentina 1973 y Estados Unidos 1972 ----------
g = q.groupby(["rama_ciiu_rev2", "codigo_escala"]).agg(va=("valor_agregado", "sum"), vbp=("produccion", "sum"), p=("personal_total", "sum"), e=("establecimientos", "sum"), pg=("pagos_a_terceros", "sum")).reset_index()
g["y"] = np.log(g.va / g.vbp); g["x"] = np.log(g.p / g.e)
g = g[np.isfinite(g.y) & np.isfinite(g.x) & (g.va < g.vbp) & (g.pg < 0.5 * g.vbp)].copy()   # sin filas con valor agregado mayor que la producción o pagos fuera de rango
D, nd = dummies(g.rama_ciiu_rev2); ta, na = wls(g.y, np.column_stack([np.ones(len(g)), g.x, D]), g.p, ["const", "x"] + nd)
g["y2"] = 100 * g.pg / g.vbp; tp, _ = wls(g.y2, np.column_stack([np.ones(len(g)), g.x, D]), g.p, ["const", "x"] + nd)
W = (4, 2, 1, 7, 7, 8, 7, 7, 8, 8, 8, 8, 7, 8); us = []
for ln in open(us_path, encoding="ascii", errors="replace"):
    ln = ln.rstrip("\n"); p = 0; f = []
    for w in W: f.append(ln[p:p + w]); p += w
    try: us.append(dict(sic=int(f[0]), cl=int(f[1]), est=float(f[3]), emp=float(f[4]), va=float(f[9]), mat=float(f[10]), vs=float(f[11])))
    except ValueError: pass
U = pd.DataFrame(us); tot = U[(U.sic == 0) & (U.cl > 0)].copy()
u4 = U[(U.sic % 100 != 0) & (U.sic > 0) & (U.cl > 0) & (U.est > 0) & (U.emp > 0) & (U.va > 0) & (U.vs > 0)].copy()
u4["y"] = np.log(u4.va / u4.vs); u4["x"] = np.log(1000 * u4.emp / u4.est)
D, nd = dummies(u4.sic); tu, nu = wls(u4.y, np.column_stack([np.ones(len(u4)), u4.x, D]), u4.emp, ["const", "x"] + nd)
print("\n2. Elasticidad de (valor agregado / valor de producción) al tamaño, dentro de la rama")
print("   Argentina 1973: %.4f (ee %.4f), n=%d | Estados Unidos 1972: %.4f (ee %.4f), n=%d" % (ta.coef["x"], ta.ee["x"], na, tu.coef["x"], tu.ee["x"], nu))
print("   Argentina 1973, pagos a terceros (%% de la producción) sobre log del tamaño, dentro de la rama: %.3f (ee %.3f)" % (tp.coef["x"], tp.ee["x"]))
# por clase de tamaño, toda la industria
ar = pd.read_csv(f"{dat}/cne1974_cuadro6c_pagos_a_terceros_por_escala.csv").groupby("clase").valor_produccion.sum()
va = pd.read_csv(f"{dat}/cne1974_division_tamanio.csv").groupby("clase").apply(lambda h: (h.valor_agregado_neto_impuestos_internos + h.impuestos_internos).sum())
V = pd.DataFrame({"argentina_1973": (va / ar).values}, index=["Hasta 5", "6 a 10", "11 a 50", "51 a 100", "Más de 100"])
tot["g"] = pd.cut(tot.cl, [0, 1, 2, 4, 5, 10], labels=["1 a 4", "5 a 9", "10 a 49", "50 a 99", "100 y más"])
vu = tot.groupby("g", observed=True).apply(lambda h: h.va.sum() / h.vs.sum()); V["clase_eeuu"] = vu.index.values; V["eeuu_1972"] = vu.values
print(V.round(3).to_string()); print("   Totales: Argentina %.3f | Estados Unidos %.3f" % (va.sum() / ar.sum(), tot.va.sum() / tot.vs.sum()))
V.round(4).to_csv(f"{out}/integracion_vertical_va_sobre_vbp_por_tamanio.csv")
pd.DataFrame([dict(pais="Argentina 1973", elasticidad=ta.coef["x"], ee=ta.ee["x"], n=na), dict(pais="Estados Unidos 1972", elasticidad=tu.coef["x"], ee=tu.ee["x"], n=nu)]).round(5).to_csv(f"{out}/integracion_vertical_elasticidad.csv", index=False)

# ---------- 3. Por división, 1973 y 1984 ----------
NOM = {1: "Hasta 5", 2: "6 a 10", 3: "11 a 50", 4: "51 a 100", 5: "Más de 100"}
x84 = pd.read_csv(f"{dat}/cne1985_cuadro6_division_tamanio.csv"); x84 = x84[x84.escala > 0]
q["clase5"] = pd.cut(q.codigo_escala, [0, 3, 4, 8, 10, 16], labels=[1, 2, 3, 4, 5]).astype(int)
f = []
for dv in sorted(x84.division.unique()):
    a = q[q["div"] == str(dv)]; b = x84[x84.division == dv]
    def r73(cls): h = a[a.clase5.isin(cls)]; return h.valor_agregado.sum() / h.personal_total.sum(), 100 * h.pagos_a_terceros.sum() / h.produccion.sum()
    def r84(cls): h = b[b.escala.isin(cls)]; return h.valor_agregado_censal.sum() / h.personal_total.sum(), 100 * h.pagos_a_terceros.sum() / h.valor_produccion.sum()
    c73, g73, c84, g84 = r73([1, 2]), r73([5]), r84([1, 2]), r84([5])
    f.append(dict(division=dv, va_chico_sobre_grande_1973=c73[0] / g73[0], va_chico_sobre_grande_1984=c84[0] / g84[0], pagos_grande_1973=g73[1], pagos_grande_1984=g84[1], pagos_total_1973=r73([1, 2, 3, 4, 5])[1], pagos_total_1984=r84([1, 2, 3, 4, 5])[1]))
F = pd.DataFrame(f); F["cambio_brecha"] = np.log(F.va_chico_sobre_grande_1984 / F.va_chico_sobre_grande_1973); F["cambio_pagos_grande"] = F.pagos_grande_1984 - F.pagos_grande_1973
print("\n3. Por división (1973: filas controladas del cuadro 1 l; 1984: cuadro 6 completo)"); print(F.round(3).to_string(index=False))
print("   Correlación de rangos entre el cambio de (chico/grande) y el cambio de los pagos de la planta grande: %.2f (9 divisiones)" % spearman(F.cambio_brecha, F.cambio_pagos_grande))
print("   Nivel 1973: %.2f | nivel 1984: %.2f" % (spearman(F.va_chico_sobre_grande_1973, F.pagos_grande_1973), spearman(F.va_chico_sobre_grande_1984, F.pagos_grande_1984)))
rng = np.random.default_rng(1); r0 = spearman(F.cambio_brecha, F.cambio_pagos_grande); perm = [spearman(F.cambio_brecha.values, rng.permutation(F.cambio_pagos_grande.values)) for _ in range(20000)]
G = F[F.division != 37]
print("   Valor p por permutación (dos colas): %.3f | sin la división 37: correlación %.2f (8 divisiones)" % (np.mean(np.abs(perm) >= abs(r0)), spearman(G.cambio_brecha, G.cambio_pagos_grande)))
F.round(4).to_csv(f"{out}/integracion_externa_por_division_1973_1984.csv", index=False)
