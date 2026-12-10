# Dos predicciones del modelo de rentas de permisos de importacion, con datos ya transcriptos.
# A. La prima salarial por tamanio antes y despues de la unificacion cambiaria de 1991: elasticidad del salario, del valor agregado
#    por ocupado y de la participacion del salario al tamanio, dentro de cada division, en 1973, 1984 y 1993.
#    Para que el salario por ocupado no dependa de la proporcion de duenios y familiares se usan las clases de 11 ocupados y mas.
# B. La brecha por tamanio de cada rama en 1973 contra la dependencia de insumos importados de su sector (matriz de 1950, CEPAL 1959).
# Uso: python rentas_de_permisos_dos_predicciones.py cne1974_division_tamanio.csv cne1985_cuadro6_division_tamanio.csv \
#        cne1994_cuadro3_division_tamanio.csv ramas_1973_pendientes_y_financiamiento.csv cepal1959_matriz_1950_sectores_industriales.csv salida
import sys, os, itertools, numpy as np, pandas as pd
f74, f85, f94, framas, fmat, out = sys.argv[1:7]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
R3 = {15: 31, 16: 31, 17: 32, 18: 32, 19: 32, 20: 33, 36: 33, 21: 34, 22: 34, 23: 35, 24: 35, 25: 35, 26: 36, 27: 37,
      28: 38, 29: 38, 30: 38, 31: 38, 32: 38, 33: 38, 34: 38, 35: 38}

# ------------------------------------------------------------------ A. prima salarial por tamanio, 1973, 1984 y 1993
a = pd.read_csv(f74).rename(columns={"division": "d", "clase": "k", "establecimientos": "e", "personal_total": "p", "remuneracion_al_trabajo": "w"})
a["va"] = a.valor_agregado_neto_impuestos_internos + a.impuestos_internos; a["g"] = a.d; a = a[a.k >= 3]
b = pd.read_csv(f85); b = b[b.escala >= 3].rename(columns={"division": "d", "escala": "k", "establecimientos": "e", "personal_total": "p", "remuneracion": "w", "valor_agregado_censal": "va"}); b["g"] = b.d
c = pd.read_csv(f94); c = c[c.orden_tamanio >= 0].copy(); c["con"] = c.valor_agregado.notna() & c.puestos_total.notna() & c.remuneraciones.notna()
comp = c.groupby("division").con.all(); c = c[c.con].rename(columns={"orden_tamanio": "k", "locales": "e", "puestos_total": "p", "remuneraciones": "w", "valor_agregado": "va", "puestos_asalariados": "pa"})
c["d"] = c.division.map(R3); c["g"] = c.division; c["completa"] = c.division.map(comp)
c11 = c[c.k >= 4]
def junta(x):   # divisiones Rev. 3 sumadas a las de la Rev. 2
    y = x.groupby(["d", "k"], as_index=False)[["e", "p", "w", "va", "pa"]].sum(); y["g"] = y.d; return y

def ef(x, dep, peso="p"):
    """Pendiente de log(dep) sobre log(tamanio medio de la clase) con efectos fijos de g, ponderada; error agrupado por g."""
    x = x[(x.e > 0) & (x.p > 0) & (x.va > 0) & (x.w > 0)].copy()
    x["lx"] = np.log(x.p / x.e)
    x["ly"] = {"salario": np.log(x.w / x.p), "va": np.log(x.va / x.p), "part": np.log(x.w / x.va),
               "salario_asal": np.log(x.w / x.pa) if "pa" in x else np.nan}[dep]
    x = x[x.groupby("g").g.transform("size") >= 2]; wt = x[peso].values
    def dm(col):
        s = (x[col] * wt).groupby(x.g).transform("sum") / pd.Series(wt, index=x.index).groupby(x.g).transform("sum"); return (x[col] - s).values
    X, Y = dm("lx"), dm("ly"); bta = (wt * X * Y).sum() / (wt * X * X).sum(); u = Y - bta * X
    sc = pd.Series(wt * X * u).groupby(x.g.values).sum(); G = len(sc); n = len(x)
    ee = np.sqrt((sc ** 2).sum()) / (wt * X * X).sum() * np.sqrt(G / (G - 1) * (n - 1) / (n - G - 1))
    return bta, ee, n, G

filas = []
for et, x in (("1973, 9 divisiones, 3 clases de 11 y mas", a), ("1984, 9 divisiones, 3 clases de 11 y mas", b),
              ("1973, sin la division 39", a[a.d < 39]), ("1984, sin la division 39", b[b.d < 39]),
              ("1993, divisiones Rev. 3 completas, 7 clases de 11 y mas", c11[c11.completa]),
              ("1993, todas las celdas con dato", c11),
              ("1993, sumado a divisiones Rev. 2 (completas)", junta(c11[c11.completa])),
              ("1993, 11 y mas, salario por asalariado (completas)", c11[c11.completa]),
              ("1993, todas las clases, salario por asalariado (completas)", c[c.completa])):
    r = dict(muestra=et)
    for dep in (("salario_asal", "va", "part") if "asalariado" in et else ("salario", "va", "part")):
        bt, ee, n, G = ef(x.assign(w=x.w, p=x.p), dep) if dep != "part" or "asalariado" not in et else ef(x, dep)
        r[{"salario": "salario", "salario_asal": "salario", "va": "valor_agregado_por_ocupado", "part": "participacion_del_salario"}[dep]] = bt
        r[{"salario": "ee_salario", "salario_asal": "ee_salario", "va": "ee_va", "part": "ee_part"}[dep]] = ee
    r["celdas"], r["grupos"] = n, G; filas.append(r)
A = pd.DataFrame(filas); print("A. Elasticidad al tamanio dentro de la division (efectos fijos de division, ponderado por personal)"); print(A.round(3).to_string(index=False))

# razon entre la clase mas grande y la de 11 a 50, a composicion de divisiones del propio censo
def razon(x, chico, grande, col):
    cc, gg = x[x.k.isin(chico)], x[x.k.isin(grande)]
    return (gg[col].sum() / gg.p.sum()) / (cc[col].sum() / cc.p.sum())
cR = c[c.completa]
Rz = pd.DataFrame([dict(anio=1973, clases="mas de 100 sobre 11 a 50", salario=razon(a, [3], [5], "w"), valor_agregado=razon(a, [3], [5], "va")),
                   dict(anio=1984, clases="mas de 100 sobre 11 a 50", salario=razon(b, [3], [5], "w"), valor_agregado=razon(b, [3], [5], "va")),
                   dict(anio=1993, clases="mas de 150 sobre 11 a 50", salario=razon(cR, [4, 5, 6], [8, 9, 10], "w"), valor_agregado=razon(cR, [4, 5, 6], [8, 9, 10], "va")),
                   dict(anio=1993, clases="mas de 50 sobre 11 a 50", salario=razon(cR, [4, 5, 6], [7, 8, 9, 10], "w"), valor_agregado=razon(cR, [4, 5, 6], [7, 8, 9, 10], "va")),
                   dict(anio=1973, clases="mas de 50 sobre 11 a 50", salario=razon(a, [3], [4, 5], "w"), valor_agregado=razon(a, [3], [4, 5], "va")),
                   dict(anio=1984, clases="mas de 50 sobre 11 a 50", salario=razon(b, [3], [4, 5], "w"), valor_agregado=razon(b, [3], [4, 5], "va"))])
print("\nRemuneracion y valor agregado por ocupado, clase grande sobre la de 11 a 50"); print(Rz.round(3).to_string(index=False))

# por division Rev. 2: pendientes del salario y del valor agregado, 11 ocupados y mas
def pend(x, dep):
    x = x[(x.e > 0) & (x.p > 0) & (x.va > 0) & (x.w > 0)]
    if len(x) < 3: return np.nan
    lx = np.log(x.p / x.e); ly = np.log((x.w if dep == "w" else x.va) / x.p)
    return np.cov(lx, ly, aweights=x.p)[0, 1] / np.cov(lx, lx, aweights=x.p)[0, 1]
cj = junta(c11[c11.completa]); D = []
for d in range(31, 39):
    D.append(dict(division=d, salario_1973=pend(a[a.d == d], "w"), salario_1984=pend(b[b.d == d], "w"), salario_1993=pend(cj[cj.d == d], "w"),
                  va_1973=pend(a[a.d == d], "va"), va_1984=pend(b[b.d == d], "va"), va_1993=pend(cj[cj.d == d], "va")))
D = pd.DataFrame(D); D["d_salario_8493"] = D.salario_1993 - D.salario_1984; D["d_va_8493"] = D.va_1993 - D.va_1984
print("\nPor division, 11 ocupados y mas"); print(D.round(3).to_string(index=False))
print("Divisiones donde baja la pendiente del salario 1984-1993:", int((D.d_salario_8493 < 0).sum()), "de 8; la del valor agregado:", int((D.d_va_8493 < 0).sum()), "de 8")

# ------------------------------------------------------------------ B. brecha por rama (1973) e insumos importados (matriz de 1950)
def sector(r):
    t = int(str(int(r))[:3])
    return ("alimentos" if t in (311, 312, 313) else "tabaco" if t == 314 else "textiles" if t == 321 else "confecciones" if t == 322 else
            "cuero" if t in (323, 324) else "madera" if t in (331, 332) else "papel" if t in (341, 342) else "quimicos" if t in (351, 352) else
            "combustibles" if t in (353, 354) else "caucho" if t == 355 else "piedras" if t in (361, 362, 369) else "metales" if t in (371, 372, 381) else
            "vehiculos_maq" if t in (382, 384) else "maq_electrica" if t == 383 else "otras")
m = pd.read_csv(fmat).set_index("sector"); r = pd.read_csv(framas); r["sector"] = r.rama_ciiu_rev2.map(sector)
r["m"] = r.sector.map(m.coef_insumo_importado); r["m2"] = r.sector.map(m.imp_sobre_insumos)
print("\nB. Ramas:", len(r), "| sectores:", r.sector.nunique(), "| ramas por sector:", r.sector.value_counts().to_dict())

def entre_ramas(d, dep, x, pond):
    d = d.dropna(subset=[dep, x]); w = d.personal.values if pond else np.ones(len(d)); g = d.sector.values; X = np.column_stack([np.ones(len(d)), d[x].values]); y = d[dep].values
    def aj(yy):
        XtW = X.T * w; bt = np.linalg.solve(XtW @ X, XtW @ yy); u = yy - X @ bt
        S = np.zeros((2, 2))
        for s in np.unique(g):
            v = (X[g == s] * (w[g == s] * u[g == s])[:, None]).sum(0); S += np.outer(v, v)
        V = np.linalg.inv(XtW @ X) @ S @ np.linalg.inv(XtW @ X); return bt[1], np.sqrt(V[1, 1])
    b1, e1 = aj(y); t0 = b1 / e1
    # valor p: signos por sector con la hipotesis nula impuesta, recorriendo todas las combinaciones
    mu = (w * y).sum() / w.sum(); u0 = y - mu; ss = np.unique(g); ts = []
    for sg in itertools.product((1, -1), repeat=len(ss) - 1):
        sgn = dict(zip(ss, (1,) + sg)); yb = mu + u0 * np.array([sgn[k] for k in g]); bb, eb = aj(yb); ts.append(bb / eb)
    return b1, e1, float(np.mean(np.abs(ts) >= abs(t0) - 1e-12)), len(d), len(ss)
def rk(v): return pd.Series(np.asarray(v, float)).rank().values
def sp(x, y, n=200000):
    rx, ry = rk(x), rk(y); r0 = np.corrcoef(rx, ry)[0, 1]; rng = np.random.default_rng(20261205)
    P = np.array([rng.permutation(rx) for _ in range(n)]); P = P - P.mean(1, keepdims=True); yc = ry - ry.mean()
    return float(r0), float(np.mean(np.abs(P @ yc / np.sqrt((P ** 2).sum(1) * (yc ** 2).sum())) >= abs(r0) - 1e-12))
B = []
for et, d in (("ramas con pendiente estimada (sin tabaco ni refinacion de petroleo)", r), ("solo las ramas con pendiente del salario", r[r.pend_salario.notna()])):
    for dep, nd in (("pend_va", "elasticidad del valor agregado por ocupado al tamanio"), ("pend_salario", "elasticidad del salario al tamanio"), ("pend_hp", "elasticidad de la fuerza motriz por ocupado al tamanio")):
        for x, nx in (("m", "importaciones sobre produccion"), ("m2", "importaciones sobre insumos")):
            for pond in (True, False):
                b1, e1, p, n, G = entre_ramas(d, dep, x, pond); B.append(dict(muestra=et, variable=nd, medida=nx, ponderado=pond, coef=b1, ee=e1, p=p, ramas=n, sectores=G))
B = pd.DataFrame(B); print(B.round(3).to_string(index=False))
def pm(g, col):
    h = g.dropna(subset=[col]); return np.average(h[col], weights=h.personal) if len(h) else np.nan
S = pd.DataFrame({s_: dict(ramas=len(g), ramas_con_salario=int(g.pend_salario.notna().sum()), personal=g.personal.sum(), pend_va=pm(g, "pend_va"),
        pend_salario=pm(g, "pend_salario"), pend_hp=pm(g, "pend_hp"), m=g.m.iloc[0], m2=g.m2.iloc[0]) for s_, g in r.groupby("sector")}).T.sort_values("m")
print("\nPor sector de la matriz (promedio de las ramas ponderado por personal)"); print(S.round(3).to_string())
C = []
for dep in ("pend_va", "pend_salario", "pend_hp"):
    for x in ("m", "m2"):
        T = S.dropna(subset=[dep, x]); r0, p0 = sp(T[x], T[dep]); C.append(dict(variable=dep, medida=x, sectores=len(T), correlacion_de_rangos=r0, p=p0))
C = pd.DataFrame(C); print(C.round(3).to_string(index=False))
A.round(4).to_csv(f"{out}/rentas_A_elasticidad_del_salario_al_tamanio_1973_1984_1993.csv", index=False); Rz.round(4).to_csv(f"{out}/rentas_A_razon_grande_sobre_11_a_50.csv", index=False)
D.round(4).to_csv(f"{out}/rentas_A_por_division.csv", index=False); B.round(4).to_csv(f"{out}/rentas_B_brecha_por_rama_e_insumos_importados.csv", index=False)
S.round(4).to_csv(f"{out}/rentas_B_por_sector.csv"); C.round(4).to_csv(f"{out}/rentas_B_correlaciones_por_sector.csv", index=False)
