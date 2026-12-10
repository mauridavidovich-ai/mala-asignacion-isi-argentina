# 34. Controles del dato por tamanio de 1993.
# a) Elasticidad al tamanio del valor de produccion, del valor agregado y de la remuneracion por ocupado, 1984 y 1993 (y 1973 donde hay dato),
#    con efectos fijos de division: el valor de produccion no depende de la definicion de valor agregado, que cambia entre censos
#    (censal en 1974 y 1985: produccion menos materias primas, combustibles, energia y pagos a terceros; bruto en 1994: descuenta todo el consumo intermedio).
# b) Lo mismo en las divisiones 33, 34, 36 y 37, que son las que tienen todas sus divisiones de la CIIU Rev. 3 completas en 1993.
# c) Empleo y establecimientos por tamanio en 1973, 1984 y 1993. Para 1993, porcentajes del cuadro III del tomo 5 del CNE 1994 (pag. 22)
#    por los totales de unidades productivas del mismo tomo (90.386 locales y 1.009.483 puestos: suma de las once clases de tamano del cuadro 3, datos/cne1994_cuadro3_total_por_tamanio_del_local.csv).
# Uso: python 34_controles_1993_produccion_y_empleo_por_tamanio.py cne1974_division_tamanio.csv cne1985_cuadro6_division_tamanio.csv cne1994_cuadro3_division_tamanio.csv salida
import sys, os, numpy as np, pandas as pd
f74, f85, f94, out = sys.argv[1:5]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
R3 = {15: 31, 16: 31, 17: 32, 18: 32, 19: 32, 20: 33, 36: 33, 21: 34, 22: 34, 23: 35, 24: 35, 25: 35, 26: 36, 27: 37, 28: 38, 29: 38, 30: 38, 31: 38, 32: 38, 33: 38, 34: 38, 35: 38}
a = pd.read_csv(f74).rename(columns={"division": "d", "clase": "k", "establecimientos": "e", "personal_total": "p", "remuneracion_al_trabajo": "w"}); a["va"] = a.valor_agregado_neto_impuestos_internos + a.impuestos_internos; a["g"] = a.d
b = pd.read_csv(f85); b = b[b.escala > 0].rename(columns={"division": "d", "escala": "k", "establecimientos": "e", "personal_total": "p", "remuneracion": "w", "valor_agregado_censal": "va", "valor_produccion": "vp"}); b["g"] = b.d
c = pd.read_csv(f94); c = c[c.orden_tamanio >= 0].copy(); c["con"] = c.valor_agregado.notna() & c.puestos_total.notna() & c.remuneraciones.notna()
c = c[c.division.map(c.groupby("division").con.all())].rename(columns={"orden_tamanio": "k", "locales": "e", "puestos_total": "p", "remuneraciones": "w", "valor_agregado": "va", "valor_produccion": "vp"}); c["d"] = c.division.map(R3); c["g"] = c.division
def ef(x, num, den="p"):
    x = x[(x.e > 0) & (x.p > 0) & (x[num] > 0)].copy(); x["lx"] = np.log(x.p / x.e); x["ly"] = np.log(x[num] / x[den]); wt = x.p.values
    def dm(col): return (x[col] - (x[col] * wt).groupby(x.g).transform("sum") / pd.Series(wt, index=x.index).groupby(x.g).transform("sum")).values
    X, Y = dm("lx"), dm("ly"); bt = (wt * X * Y).sum() / (wt * X * X).sum(); u = Y - bt * X
    sc = pd.Series(wt * X * u).groupby(x.g.values).sum(); G = len(sc); n = len(x)
    return bt, np.sqrt((sc ** 2).sum()) / (wt * X * X).sum() * np.sqrt(G / (G - 1) * (n - 1) / (n - G - 1)), n
F = []
for et, x in (("1973, 11 y mas", a[a.k >= 3]), ("1984, 11 y mas", b[b.k >= 3]), ("1993, 11 y mas (15 divisiones completas)", c[c.k >= 4]),
              ("1973, 11 y mas, divisiones 33, 34, 36 y 37", a[(a.k >= 3) & a.d.isin([33, 34, 36, 37])]), ("1984, 11 y mas, divisiones 33, 34, 36 y 37", b[(b.k >= 3) & b.d.isin([33, 34, 36, 37])]),
              ("1993, 11 y mas, divisiones 33, 34, 36 y 37", c[(c.k >= 4) & c.d.isin([33, 34, 36, 37])]), ("1973, todas las clases", a), ("1984, todas las clases", b), ("1993, todas las clases", c)):
    r = dict(muestra=et)
    for nombre, num, den in (("produccion_por_ocupado", "vp", "p"), ("valor_agregado_por_ocupado", "va", "p"), ("remuneracion_por_ocupado", "w", "p"), ("valor_agregado_sobre_produccion", "va", "vp")):
        if num in x and den in x: bt, ee, n = ef(x, num, den); r[nombre] = round(bt, 3); r["ee_" + nombre] = round(ee, 3)
    F.append(r)
F = pd.DataFrame(F); print(F.to_string(index=False)); F.to_csv(f"{out}/elasticidades_al_tamanio_produccion_valor_agregado_y_remuneracion.csv", index=False)
V = pd.concat([b.groupby("k").apply(lambda g: g.va.sum() / g.vp.sum()).rename("va_sobre_produccion").reset_index().assign(anio=1984),
               c.groupby("k").apply(lambda g: g.va.sum() / g.vp.sum()).rename("va_sobre_produccion").reset_index().assign(anio=1993)]); print(V.round(3).to_string(index=False))
V.round(4).to_csv(f"{out}/valor_agregado_sobre_produccion_por_clase_1984_1993.csv", index=False)
e73 = a.groupby("k")[["e", "p"]].sum(); e84 = b.groupby("k")[["e", "p"]].sum(); cl = ("hasta 10", "11 a 50", "51 y mas", "mas de 150")
pp = {"hasta 10": 22.4, "11 a 50": 24.5, "51 y mas": 53.1, "mas de 150": 34.3}; pe = {"hasta 10": 83.6, "11 a 50": 12.9, "51 y mas": 3.5, "mas de 150": 1.0}
T = pd.DataFrame({"personal_1973": [e73.p[[1, 2]].sum(), e73.p[3], e73.p[[4, 5]].sum(), e73.p[5]], "personal_1984": [e84.p[[1, 2]].sum(), e84.p[3], e84.p[[4, 5]].sum(), e84.p[5]],
                  "puestos_1993": [1009483 * pp[k] / 100 for k in cl], "establecimientos_1973": [e73.e[[1, 2]].sum(), e73.e[3], e73.e[[4, 5]].sum(), e73.e[5]],
                  "establecimientos_1984": [e84.e[[1, 2]].sum(), e84.e[3], e84.e[[4, 5]].sum(), e84.e[5]], "locales_1993": [90386 * pe[k] / 100 for k in cl]},
                 index=["hasta 10", "11 a 50", "51 y mas", "mas de 100 (1993: mas de 150)"])
T["cambio_personal_1973_1984_pct"] = 100 * (T.personal_1984 / T.personal_1973 - 1); T["cambio_personal_1984_1993_pct"] = 100 * (T.puestos_1993 / T.personal_1984 - 1)
T["participacion_1973_pct"] = 100 * T.personal_1973 / e73.p.sum(); T["participacion_1984_pct"] = 100 * T.personal_1984 / e84.p.sum(); T["participacion_1993_pct"] = 100 * T.puestos_1993 / 1009483
print(T.round(1).to_string()); print("Total 1984-1993:", round(100 * (1009483 / e84.p.sum() - 1), 1), "%"); T.round(1).to_csv(f"{out}/empleo_y_establecimientos_por_tamanio_1973_1984_1993.csv")
