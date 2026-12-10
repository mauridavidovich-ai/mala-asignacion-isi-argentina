# 30. La brecha por tamanio dentro de cada division (CIIU Rev. 2) en 1973, 1984 y 1993, y la proteccion previa a la apertura de 1989-1991.
# Medida: pendiente del logaritmo del valor agregado por ocupado sobre el logaritmo del tamanio medio de la clase, ponderada por personal.
# Para 1993 se calculan dos variantes: solo las divisiones de la CIIU Rev. 3 con todas sus clases de tamanio con dato ("completas")
# y todas las celdas con dato ("todas"). La proteccion de 1969 y los aranceles de 1976 y 1977 por division salen del script 21.
# Fuentes: CNE 1974 (cuadros 2 c y 3 e), CNE 1985 (cuadro 6) y CNE 1994 (cuadro 3), transcriptos; Balassa (1982), tabla 5.9; Nogues (1986), tabla 6.
# Uso: python 30_brecha_por_division_1973_1993_y_proteccion.py cne1974_division_tamanio.csv cne1985_cuadro6_division_tamanio.csv \
#          cne1994_cuadro3_division_tamanio.csv brecha_por_tamanio_por_division_1973_1984.csv carpeta_de_salida
import sys, os, itertools, numpy as np, pandas as pd
f74, f85, f94, f21, out = sys.argv[1:6]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
# Divisiones de la CIIU Rev. 3 (censo de 1994) llevadas a las de la CIIU Rev. 2 (censos de 1974 y 1985). La 37 (reciclamiento) no esta en el cuadro.
R3 = {15: 31, 16: 31, 17: 32, 18: 32, 19: 32, 20: 33, 36: 33, 21: 34, 22: 34, 23: 35, 24: 35, 25: 35, 26: 36, 27: 37,
      28: 38, 29: 38, 30: 38, 31: 38, 32: 38, 33: 38, 34: 38, 35: 38}
NOM = {31: "Alimentos, bebidas y tabaco", 32: "Textiles, confecciones y cuero", 33: "Madera y muebles", 34: "Papel e imprenta",
       35: "Quimicos, petroleo y caucho", 36: "Minerales no metalicos", 37: "Metalicas basicas", 38: "Productos metalicos, maquinaria y equipo", 39: "Otras"}

def pend(g):
    g = g[(g.va > 0) & (g.p > 0) & (g.e > 0)]
    if len(g) < 3: return np.nan
    x, y = np.log(g.p / g.e), np.log(g.va / g.p)
    return np.cov(x, y, aweights=g.p)[0, 1] / np.cov(x, x, aweights=g.p)[0, 1]

a = pd.read_csv(f74).rename(columns={"division": "d", "clase": "k", "establecimientos": "e", "personal_total": "p"})
a["va"] = a.valor_agregado_neto_impuestos_internos + a.impuestos_internos
b = pd.read_csv(f85); b = b[b.escala > 0].rename(columns={"division": "d", "escala": "k", "establecimientos": "e", "personal_total": "p", "valor_agregado_censal": "va"})
c = pd.read_csv(f94); tot = c[c.orden_tamanio < 0]; c = c[c.orden_tamanio >= 0].copy()
c["con"] = c.valor_agregado.notna() & c.puestos_total.notna(); c["d"] = c.division.map(R3)
comp = c.groupby("division").con.all(); completas = sorted(comp[comp].index)
print("1993: celdas", len(c), "| con dato", int(c.con.sum()), "| divisiones Rev. 3 completas:", len(completas), "de", c.division.nunique())
print("      divisiones con celdas sin dato:", sorted(comp[~comp].index))
def junta(x):
    return x.groupby(["d", "orden_tamanio"], as_index=False).agg(e=("locales", "sum"), p=("puestos_total", "sum"), va=("valor_agregado", "sum")).rename(columns={"orden_tamanio": "k"})
c_todas, c_comp = junta(c[c.con]), junta(c[c.con & c.division.isin(completas)])
cob = pd.DataFrame({"puestos_total_division": tot.assign(d=tot.division.map(R3)).groupby("d").puestos_total.sum(),
                    "puestos_completas": c_comp.groupby("d").p.sum(), "puestos_todas": c_todas.groupby("d").p.sum()})

f = []
for d in range(31, 40):
    A, B, C1, C2 = a[a.d == d], b[b.d == d], c_comp[c_comp.d == d], c_todas[c_todas.d == d]
    f.append(dict(division_ciiu_rev2=d, nombre=NOM[d], pendiente_1973=pend(A), pendiente_1984=pend(B),
                  pendiente_1993_completas=pend(C1) if len(C1) else np.nan, pendiente_1993_todas=pend(C2) if len(C2) else np.nan,
                  puestos_1993_completas=C1.p.sum(), puestos_1993_todas=C2.p.sum()))
F = pd.DataFrame(f).merge(pd.read_csv(f21)[["division_ciiu_rev2", "prot69", "arancel_1976", "arancel_1977"]], on="division_ciiu_rev2", how="left")
F["d_7384"] = F.pendiente_1984 - F.pendiente_1973
for v in ("completas", "todas"):
    F[f"d_8493_{v}"] = F[f"pendiente_1993_{v}"] - F.pendiente_1984; F[f"dd_{v}"] = F[f"d_8493_{v}"] - F.d_7384
def agr(x): return x.groupby("k", as_index=False)[["e", "p", "va"]].sum()
T = dict(division_ciiu_rev2=0, nombre="Toda la industria", pendiente_1973=pend(agr(a)), pendiente_1984=pend(agr(b)),
         pendiente_1993_completas=pend(agr(c_comp)), pendiente_1993_todas=pend(agr(c_todas)), puestos_1993_completas=c_comp.p.sum(), puestos_1993_todas=c_todas.p.sum())
print(F.round(3).to_string(index=False)); print("\nToda la industria:", {k: round(v, 3) for k, v in T.items() if k.startswith("pend")})
print("\nCobertura de 1993 (puestos):"); print(cob.round(0).to_string())

# Correlacion de rangos y valor p exacto por permutacion (se recorren todas las permutaciones de las divisiones).
def rk(v): return pd.Series(np.asarray(v, float)).rank().values
def sp(x, y):
    rx, ry = rk(x), rk(y); r0 = np.corrcoef(rx, ry)[0, 1]
    P = np.array(list(itertools.permutations(rx))); P = P - P.mean(1, keepdims=True); yc = ry - ry.mean()
    r = P @ yc / np.sqrt((P ** 2).sum(1) * (yc ** 2).sum())
    return float(r0), float(np.mean(np.abs(r) >= abs(r0) - 1e-12))
res = []
for y, et in (("d_7384", "cambio de la pendiente 1973-1984"), ("d_8493_completas", "cambio 1984-1993, divisiones completas"), ("d_8493_todas", "cambio 1984-1993, todas las celdas"),
              ("dd_completas", "cambio 1984-1993 menos cambio 1973-1984, divisiones completas"), ("dd_todas", "cambio 1984-1993 menos cambio 1973-1984, todas las celdas")):
    for x, ex in (("prot69", "proteccion nominal de 1969"), ("arancel_1976", "arancel legal de octubre de 1976"), ("arancel_1977", "arancel legal de diciembre de 1977")):
        g = F.dropna(subset=[y, x]); r, p = sp(g[x], g[y]); res.append(dict(variable=et, exposicion=ex, divisiones=len(g), correlacion_de_rangos=r, p=p))
R = pd.DataFrame(res); print("\nCorrelacion de rangos entre el cambio de la pendiente y la proteccion previa"); print(R.round(3).to_string(index=False))
pd.concat([F, pd.DataFrame([T])]).round(4).to_csv(f"{out}/brecha_por_division_1973_1984_1993.csv", index=False)
R.round(4).to_csv(f"{out}/correlaciones_cambio_de_la_brecha_y_proteccion_previa.csv", index=False)
cob.round(0).to_csv(f"{out}/cobertura_1993_por_division.csv")
