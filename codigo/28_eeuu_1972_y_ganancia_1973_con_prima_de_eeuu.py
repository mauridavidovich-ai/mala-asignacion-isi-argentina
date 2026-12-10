# Referencia de Estados Unidos dentro de la industria (1972) y ganancia de 1973 descontando la prima por tamaño de Estados Unidos.
#
# Uso: python 28_eeuu_1972_y_ganancia_1973_con_prima_de_eeuu.py f2722960.txt cne1974_division_tamanio.csv nberces.csv salida
#   f2722960.txt: Census of Manufactures 1972 por industria (SIC a cuatro dígitos) y clase de empleo
#                 ("Census Establishment Size Distribution Data", Harvard Dataverse, doi:10.7910/DVN/QAWUV5)
#   cne1974_division_tamanio.csv: Censo Nacional Económico 1974, división por tamaño de establecimiento (datos de 1973)
#   nberces.csv: NBER-CES Manufacturing Industry Database (para la participación del salario)
import sys, os
import numpy as np, pandas as pd

f72, f74, nber, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)

# ---------- 1. Estados Unidos 1972: elasticidad al tamaño dentro de la industria ----------
W = (4, 2, 1, 7, 7, 8, 7, 7, 8, 8, 8, 8, 7, 8)          # anchos de campo del archivo
rows = []
for ln in open(f72, encoding="ascii", errors="replace"):
    ln = ln.rstrip("\n"); p = 0; f = []
    for w in W:
        f.append(ln[p:p + w]); p += w
    try:
        rows.append(dict(sic=int(f[0]), cl=int(f[1]), est=float(f[3]), emp=float(f[4]), pay=float(f[5]),
                         pw=float(f[6]), hrs=float(f[7]), pwage=float(f[8]), va=float(f[9])))
    except ValueError:
        pass
d = pd.DataFrame(rows)
# industrias a cuatro dígitos (los códigos terminados en 00 son totales), clases de empleo 1 a 10
d = d[(d.sic % 100 != 0) & (d.cl > 0) & (d.est > 0) & (d.emp > 0) & (d.pay > 0) & (d.va > 0)].copy()
d["ls"] = np.log(d.emp * 1000 / d.est)                    # empleados por establecimiento
d["lva"] = np.log(d.va / d.emp); d["lw"] = np.log(d.pay / d.emp); d["lsh"] = np.log(d.pay / d.va)
ok = (d.pw > 0) & (d.hrs > 0) & (d.pwage > 0)
d.loc[ok, "lwh"] = np.log(d.pwage[ok] / d.hrs[ok])

def fe(df, y, x="ls", w="emp", g="sic"):
    """Regresión con efectos fijos de industria, ponderada, con errores agrupados por industria."""
    df = df.dropna(subset=[y, x]); df = df[df.groupby(g)[y].transform("size") > 1]
    ww = df[w].values
    def dm(v):
        m = (df[v] * df[w]).groupby(df[g]).transform("sum") / df[w].groupby(df[g]).transform("sum")
        return (df[v] - m).values
    yy, xx = dm(y), dm(x); b = (ww * xx * yy).sum() / (ww * xx * xx).sum(); e = yy - b * xx
    s = pd.Series(ww * xx * e).groupby(df[g].values).sum(); G = len(s); n = len(df)
    V = (s ** 2).sum() / ((ww * xx * xx).sum() ** 2) * G / (G - 1) * (n - 1) / (n - G - 1)
    return b, np.sqrt(V), n, G

res = []
for nom, sel in [("todas las clases", d.cl >= 1), ("10 empleados y más", d.cl >= 3), ("50 empleados y más", d.cl >= 5)]:
    for y, lab in [("lva", "valor agregado por empleado"), ("lw", "salario por empleado"),
                   ("lsh", "participación del salario en el valor agregado"), ("lwh", "salario por hora de obrero")]:
        b, se, n, G = fe(d[sel], y)
        res.append(dict(muestra=nom, variable=lab, elasticidad=round(b, 4), ee=round(se, 4), filas=n, industrias=G))
R = pd.DataFrame(res); R.to_csv(os.path.join(out, "elasticidades_al_tamanio_eeuu_1972.csv"), index=False)
print(R.to_string(index=False))
eta = float(R[(R.muestra == "10 empleados y más") & (R.variable == "salario por empleado")].elasticidad.iloc[0])

# ---------- 2. Argentina 1973: ganancia midiendo el trabajo en unidades de calidad ----------
RHO = 2 / 3                                               # sigma = 3
def gan(w, l, bt):
    w = w / w.sum(); l = l / l.sum(); c = w / l ** (bt * RHO); ls = c ** (1 / (1 - bt * RHO)); ls = ls / ls.sum()
    return (c * ls ** (bt * RHO)).sum() ** (1 / RHO) - 1

a = pd.read_csv(f74); a["va"] = a.valor_agregado_neto_impuestos_internos + a.impuestos_internos
t = a.groupby("clase")[["establecimientos", "personal_total", "va"]].sum()
n = pd.read_csv(nber); n = n[(n.year >= 1958) & (n.year <= 1993)]; bt = 1.5 * n.pay.sum() / n.vadd.sum()
tam = (t.personal_total / t.establecimientos).values; w = t.va.values.astype(float); l = t.personal_total.values.astype(float)
warg = np.array([0.85, 0.94, 1.00, 1.11, 1.42])           # sueldo por remunerado, censo de 1974, cuadro 3i (11 a 50 = 1)
G = [("ocupados", gan(w.copy(), l.copy(), bt), gan(w[2:].copy(), l[2:].copy(), bt)),
     ("ocupados, descontando la prima por tamaño de Estados Unidos (%.3f)" % eta,
      gan(w.copy(), l * (tam / tam[2]) ** eta, bt), gan(w[2:].copy(), (l * (tam / tam[2]) ** eta)[2:], bt)),
     ("ocupados por el salario medio de su clase", gan(w.copy(), l * warg, bt), gan(w[2:].copy(), (l * warg)[2:], bt))]
T = pd.DataFrame([dict(trabajo_medido_por=k, ganancia_pct=round(100 * x, 1), ganancia_11_y_mas_pct=round(100 * y, 1)) for k, x, y in G])
T.to_csv(os.path.join(out, "ganancia_1973_con_prima_salarial_de_eeuu.csv"), index=False)
print("\nbeta = %.3f; tamaño medio por clase:" % bt, np.round(tam, 1)); print(T.to_string(index=False))
