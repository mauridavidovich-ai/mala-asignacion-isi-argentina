# Ganancia de igualar el producto marginal del trabajo en 1973 con grupos cada vez mas finos:
# cinco clases de tamanio, dieciseis escalas, y escalas dentro de cada rama a cinco digitos.
# Datos: filas controladas del cuadro por rama y escala del censo de 1974 (64 % del personal; faltan sobre todo las plantas mas grandes).
# Uso: python 43_ganancia_1973_con_escalas_mas_finas.py datos/cne1974_cuadro1l_escalas_controladas.csv datos/nberces_s1987.csv carpeta_de_salida
import sys, os, numpy as np, pandas as pd
f, nber, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); RHO = 2 / 3
n = pd.read_csv(nber); n = n[(n.year >= 1958) & (n.year <= 1993)]; BT = 1.5 * n.pay.sum() / n.vadd.sum()
def gan(Y, L, bt=None):
    bt = BT if bt is None else bt; Y, L = np.asarray(Y, float), np.asarray(L, float); w, l = Y / Y.sum(), L / L.sum(); a = bt * RHO
    c = w / l ** a; ls = c ** (1 / (1 - a)); ls /= ls.sum(); return (c * ls ** a).sum() ** (1 / RHO) - 1
def var(Y, L):
    Y, L = np.asarray(Y, float), np.asarray(L, float); w = Y / Y.sum(); x = np.log(Y / L); return (w * (x - (w * x).sum()) ** 2).sum()
d = pd.read_csv(f); d = d[d.verificada & d.ok_va & (d.personal_total > 0) & (d.valor_agregado > 0)].copy()
print("beta = %.3f | filas %d | ramas %d | personal %d" % (BT, len(d), d.rama_ciiu_rev2.nunique(), d.personal_total.sum()))
print(d.groupby(["codigo_escala", "escala_ocupacion"]).personal_total.agg(["count", "sum"]).to_string())
d["clase"] = d.codigo_escala.map(lambda k: 1 if k <= 3 else 2 if k == 4 else 3 if k <= 8 else 4 if k <= 10 else 5)
d["Y"], d["L"] = d.valor_agregado, d.personal_total
def uno(g): return gan(g.Y, g.L), var(g.Y, g.L)
R = []
t = d.groupby("clase")[["Y", "L"]].sum(); R.append(("Toda la industria, 5 clases de tamaño", len(t)) + uno(t))
t = d.groupby("codigo_escala")[["Y", "L"]].sum(); R.append(("Toda la industria, 15 escalas", len(t)) + uno(t))
t = d.groupby("rama_ciiu_rev2")[["Y", "L"]].sum(); R.append(("Entre ramas a cinco dígitos (sin tamaño)", len(t)) + uno(t))
R.append(("Toda la industria, celdas de rama por escala", len(d)) + uno(d))
def dentro(col):
    # ganancia dentro de cada rama entre sus clases o escalas, agregada con el peso de la rama en el valor agregado (como 'dentro de las divisiones' del trabajo)
    s, v, peso, k = 0.0, 0.0, 0.0, 0
    for r, g in d.groupby("rama_ciiu_rev2"):
        t = g.groupby(col)[["Y", "L"]].sum(); p = g.Y.sum()
        if len(t) >= 2: s += p * np.log(1 + gan(t.Y, t.L)); v += p * var(t.Y, t.L); k += 1
        peso += p
    return k, np.exp(s / peso) - 1, v / peso
k, G, V = dentro("clase"); R.append(("Dentro de cada rama, 5 clases de tamaño", k, G, V))
k, G, V = dentro("codigo_escala"); R.append(("Dentro de cada rama, 15 escalas", k, G, V))
T = pd.DataFrame(R, columns=["grupos", "cantidad", "ganancia", "varianza_log_producto_por_ocupado"]); T["ganancia_pct"] = 100 * T.ganancia; T["desvio"] = T.varianza_log_producto_por_ocupado ** 0.5
print(T[["grupos", "cantidad", "ganancia_pct", "varianza_log_producto_por_ocupado", "desvio"]].round(3).to_string(index=False)); T.round(4).to_csv(os.path.join(out, "ganancia_1973_con_grupos_mas_finos.csv"), index=False)
# cuanto de la clase abierta: ganancia entre las seis escalas de mas de 100 ocupados
g = d[d.clase == 5].groupby("codigo_escala")[["Y", "L"]].sum(); print("\nEntre las escalas de más de 100 ocupados: ganancia %.1f %%; producto por ocupado relativo:" % (100 * gan(g.Y, g.L)), np.round((g.Y / g.L) / (g.Y.sum() / g.L.sum()), 2).tolist())
t = d.groupby("codigo_escala")[["Y", "L"]].sum(); print("Producto por ocupado relativo por escala:", np.round((t.Y / t.L) / (t.Y.sum() / t.L.sum()), 2).tolist())
