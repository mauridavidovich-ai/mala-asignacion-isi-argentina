# Exportaciones por rama (CNE 1974, cuadro 12 a) y brecha por tamaño (cuadro 1 l), Argentina 1973; cambio 1973-1984 por división.
# Uso: python integracion_mundo_contrastes.py carpeta_de_datos salida
import sys, os, numpy as np, pandas as pd
dat, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 250)

def wls(y, X, w, nombres):
    y, X, w = np.asarray(y, float), np.asarray(X, float), np.asarray(w, float)
    Xw = X * np.sqrt(w)[:, None]; yw = y * np.sqrt(w); b = np.linalg.lstsq(Xw, yw, rcond=None)[0]; e = yw - Xw @ b
    n, k = X.shape; XtXi = np.linalg.pinv(Xw.T @ Xw); V = XtXi @ (Xw.T * e ** 2) @ Xw @ XtXi * n / (n - k)
    return pd.DataFrame({"coef": b, "ee": np.sqrt(np.diag(V))}, index=nombres), n
def spearman(a, b): return pd.Series(np.asarray(a)).rank().corr(pd.Series(np.asarray(b)).rank())

x = pd.read_csv(f"{dat}/cne1974_cuadro12a_ventas_y_exportaciones_por_rama.csv")
print("Cuadro 12 a): %d ramas; exportaciones %d de 12.719.811; ventas %d de 191.329.060" % (len(x), x.exportaciones.sum(), x.ventas.sum()))
x["div"] = x.rama.astype(str).str[:2]
D = x.groupby("div").agg(ventas=("ventas", "sum"), exportaciones=("exportaciones", "sum")); D["export_pct"] = 100 * D.exportaciones / D.ventas; D["parte_de_las_exportaciones"] = 100 * D.exportaciones / x.exportaciones.sum()
D.loc["Total"] = [x.ventas.sum(), x.exportaciones.sum(), 100 * x.exportaciones.sum() / x.ventas.sum(), 100.0]
s31 = x[x["div"] != "31"]; D.loc["Sin alimentos (31)"] = [s31.ventas.sum(), s31.exportaciones.sum(), 100 * s31.exportaciones.sum() / s31.ventas.sum(), 100 * s31.exportaciones.sum() / x.exportaciones.sum()]
print(D.round(2).to_string()); D.round(3).to_csv(f"{out}/exportaciones_por_division_1973.csv")

q = pd.read_csv(f"{dat}/cne1974_cuadro1l_escalas_controladas.csv")
q = q[q.con_datos & (q.personal_total > 0) & (q.valor_agregado > 0) & (q.produccion > 0) & (q.establecimientos > 0)].copy()
q["estrato"] = pd.cut(q.codigo_escala, [0, 4, 10, 16], labels=["chico", "medio", "grande"])
f = []
for k, g in q.groupby("rama_ciiu_rev2"):
    r = dict(rama=k, personal=g.personal_total.sum(), ltam=np.log(g.personal_total.sum() / g.establecimientos.sum()), vapo=g.valor_agregado.sum() / g.personal_total.sum())
    for e in ("chico", "grande"):
        h = g[g.estrato == e]
        if len(h):
            r["vapo_" + e] = h.valor_agregado.sum() / h.personal_total.sum(); r["pers_" + e] = h.personal_total.sum()
            hr = h[h.personal_remunerado > 0]; r["sal_" + e] = hr.sueldos_salarios.sum() / hr.personal_remunerado.sum() if len(hr) else np.nan
    g2 = g.groupby("codigo_escala").agg(va=("valor_agregado", "sum"), p=("personal_total", "sum"), e=("establecimientos", "sum"))
    if len(g2) >= 3:
        a, b = np.log(g2.p / g2.e), np.log(g2.va / g2.p); r["pendiente"] = np.cov(a, b, aweights=g2.p)[0, 1] / np.cov(a, a, aweights=g2.p)[0, 1]
    f.append(r)
R = pd.DataFrame(f).merge(x[["rama", "ventas", "exportaciones", "export_pct"]], on="rama", how="inner")
R["div"] = R.rama.astype(str).str[:2]; R["brecha"] = np.log(R.vapo_grande / R.vapo_chico); R["brecha_sal"] = np.log(R.sal_grande / R.sal_chico)
R["part_chico"] = 100 * R.pers_chico.fillna(0) / R.personal; R["lexp"] = np.log1p(R.export_pct); R["exporta5"] = (R.export_pct >= 5).astype(float)
print("\nRamas con brecha y exportaciones:", R.brecha.notna().sum(), "de", len(R))
res = []
def corre(u, nombre, y, xv, controles=(), ef=False):
    d = u.dropna(subset=[y, xv] + list(controles)); X = [np.ones(len(d)), d[xv].values] + [d[c].values for c in controles]; nom = ["const", xv] + list(controles)
    if ef: dm = pd.get_dummies(d["div"], drop_first=True).astype(float); X.append(dm.values); nom += list(dm.columns)
    t, n = wls(d[y], np.column_stack(X), d.personal, nom)
    res.append(dict(muestra=nombre, y=y, x=xv, controles="+".join(controles) or "-", ef_division=ef, n=n, coef=t.coef[xv], ee=t.ee[xv], t=t.coef[xv] / t.ee[xv], spearman=spearman(d[y], d[xv])))
S = R[R["div"] != "31"]
for u, nm in ((R, "todas"), (S, "sin alimentos")):
    for y in ("brecha", "pendiente", "brecha_sal", "part_chico"):
        corre(u, nm, y, "lexp"); corre(u, nm, y, "lexp", ("ltam",), ef=True)
    corre(u, nm, "lexp", "ltam")
T = pd.DataFrame(res); print("\nEntre ramas, 1973: variable explicativa log(1 + exportaciones en % de las ventas); ponderado por personal, errores HC1"); print(T.round(3).to_string(index=False))
T.round(4).to_csv(f"{out}/integracion_mundo_regresiones_1973.csv", index=False)
# grupos de ramas por orientación exportadora
d = R.dropna(subset=["brecha"]).copy(); d["grupo"] = pd.cut(d.export_pct, [-1, 0.5, 2, 5, 100], labels=["menos de 0,5 %", "0,5 a 2 %", "2 a 5 %", "5 % y más"])
def pm(g, c): g = g.dropna(subset=[c]); return np.average(g[c], weights=g.personal)
G = d.groupby("grupo", observed=True).apply(lambda g: pd.Series({"ramas": len(g), "personal": g.personal.sum(), "export_pct": 100 * g.exportaciones.sum() / g.ventas.sum(), "va_chico_sobre_grande": np.exp(-pm(g, "brecha")),
      "pendiente": pm(g, "pendiente"), "sal_chico_sobre_grande": np.exp(-pm(g, "brecha_sal")), "part_chico_pct": pm(g, "part_chico"), "tam_medio": np.exp(pm(g, "ltam"))}))
print("\nRamas agrupadas por exportaciones sobre ventas"); print(G.round(3).to_string()); G.round(4).to_csv(f"{out}/integracion_mundo_grupos_1973.csv")
ds = d[d["div"] != "31"]; G2 = ds.groupby("grupo", observed=True).apply(lambda g: pd.Series({"ramas": len(g), "va_chico_sobre_grande": np.exp(-pm(g, "brecha")), "pendiente": pm(g, "pendiente")}))
print("Sin alimentos:"); print(G2.round(3).to_string())
R.round(4).to_csv(f"{out}/integracion_mundo_ramas_1973.csv", index=False)

# por división: orientación exportadora de 1973 y cambio de la brecha 1973-1984
x84 = pd.read_csv(f"{dat}/cne1985_cuadro6_division_tamanio.csv"); x84 = x84[x84.escala > 0]; q["div"] = q.rama_ciiu_rev2.astype(str).str[:2]
q["clase5"] = pd.cut(q.codigo_escala, [0, 3, 4, 8, 10, 16], labels=[1, 2, 3, 4, 5]).astype(int); f = []
for dv in sorted(x84.division.unique()):
    a = q[q["div"] == str(dv)]; b = x84[x84.division == dv]
    r73 = lambda c: a[a.clase5.isin(c)].valor_agregado.sum() / a[a.clase5.isin(c)].personal_total.sum()
    r84 = lambda c: b[b.escala.isin(c)].valor_agregado_censal.sum() / b[b.escala.isin(c)].personal_total.sum()
    f.append(dict(division=dv, export_pct_1973=D.export_pct[str(dv)], chico_sobre_grande_1973=r73([1, 2]) / r73([5]), chico_sobre_grande_1984=r84([1, 2]) / r84([5])))
F = pd.DataFrame(f); F["cambio"] = np.log(F.chico_sobre_grande_1984 / F.chico_sobre_grande_1973)
print("\nPor división"); print(F.round(3).to_string(index=False))
rng = np.random.default_rng(1); r0 = spearman(F.cambio, F.export_pct_1973); pp = np.mean([abs(spearman(F.cambio.values, rng.permutation(F.export_pct_1973.values))) >= abs(r0) for _ in range(20000)])
print("Correlación de rangos entre exportaciones de 1973 y cambio de (chico/grande) 1973-1984: %.2f (p por permutación %.2f); con el nivel de 1973: %.2f" % (r0, pp, spearman(F.chico_sobre_grande_1973, F.export_pct_1973)))
F.round(4).to_csv(f"{out}/integracion_mundo_por_division.csv", index=False)
