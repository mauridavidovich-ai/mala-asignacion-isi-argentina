# -*- coding: utf-8 -*-
# Figura 18: establecimientos industriales según su año de fundación,
# censos de 1935, 1946 y 1954 (datos/censos_1935_1946_1954_anio_fundacion.csv).
# Tercer panel: establecimientos contados por los censos de 1946, 1948, 1950 y 1954
#   (datos/censos_industriales_1946_1954_totales.csv).
# Uso: python3 15_establecimientos_por_anio_de_fundacion.py datos/censos_1935_1946_1954_anio_fundacion.csv datos/censos_industriales_1946_1954_totales.csv <carpeta de salida>
import csv, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

BORDO, TEXTO, SUAVE = "#940028", "#111111", "#555555"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 11, "axes.edgecolor": "none",
    "axes.grid": True, "grid.color": "#E6E6E6", "grid.linewidth": 0.8, "axes.axisbelow": True,
    "xtick.color": SUAVE, "ytick.color": SUAVE, "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.titlesize": 11.5, "axes.titleweight": "bold", "axes.titlelocation": "left", "text.color": TEXTO})
num = lambda v, d=0: f"{v:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

cohortes = {}            # censo -> lista de (desde, hasta, establecimientos por año, obreros por establecimiento)
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    p = r["anio_fundacion"]
    if not p[0].isdigit(): continue                       # sin "Hasta 1850" ni "Indeterminado"
    a, b = (int(x) for x in (p.split("-") if "-" in p else (p, p)))
    if a < 1901: continue
    e, o = int(r["establecimientos"]), int(r["obreros"])
    cohortes.setdefault(int(r["censo"]), []).append((a, b + 1, e / (b - a + 1), o / e))
tabla = [(c, f"{a}-{b - 1}" if b - 1 > a else str(a), round(n), round(t, 1)) for c, l in cohortes.items() for a, b, n, t in l]
with open(sys.argv[3] + "/tabla35_establecimientos_por_anio_de_fundacion.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["censo", "fundados_en", "establecimientos_por_anio", "obreros_por_establecimiento"]); w.writerows(tabla)
for t in tabla: print(*t)

estilo = {1935: dict(color="#B3B3B3", lw=2, ls=(0, (1, 1.2))), 1946: dict(color="#6E6E6E", lw=2, ls=(0, (4, 2))), 1954: dict(color=BORDO, lw=2.4)}
def escalera(ax, l, k, **kw):
    xs, ys = [], []
    for a, b, n, t in l: xs += [a, b]; ys += [(n, t)[k]] * 2
    ax.plot(xs, ys, solid_joinstyle="miter", **kw)

fig, ax = plt.subplots(1, 3, figsize=(12.5, 5.0), gridspec_kw={"width_ratios": [1.15, 1.15, 0.8]})
fig.subplots_adjust(left=0.055, right=0.99, top=0.76, bottom=0.2, wspace=0.2)
for c, l in cohortes.items():
    escalera(ax[0], l, 0, label=f"Censo de {c}", **estilo[c]); escalera(ax[1], l, 1, label=f"Censo de {c}", **estilo[c])
# etiquetas: la camada más joven de cada censo y las tres últimas del censo de 1954
izq = dict(textcoords="offset points", ha="right", va="center", fontsize=9.5)
for c, i in ((1935, -1), (1946, -1), (1954, -3), (1954, -2)):
    a, b, n, t = cohortes[c][i]
    if c == 1935: ax[0].annotate(num(n), (1935, n), xytext=(0, 9), textcoords="offset points", ha="right", fontsize=9.5)
    else: ax[0].annotate(num(n), (a, n), xytext=(-5, 0), **izq)
    arriba = (c, i) in ((1954, -3), (1954, -2))
    ax[1].annotate(num(t, 1), ((a + b) / 2, t), xytext=(0, 6 if arriba else -15), textcoords="offset points", ha="center", fontsize=9.5)
a, b, n, t = cohortes[1954][-1]
ax[0].annotate(f"{num(n)} (1954)", (a, n), xytext=(-5, 0), **izq)
ax[1].annotate(num(t, 1), (a + 1, t), xytext=(5, 0), textcoords="offset points", ha="left", va="center", fontsize=9.5)

ax[0].set_title("Establecimientos fundados por año"); ax[0].set_ylim(0, 19000)
ax[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v)))
ax[1].set_title("Obreros por establecimiento"); ax[1].set_ylim(0, 36)
for a_ in ax[:2]:
    a_.set_xlim(1897, 1958); a_.set_xticks([1901, 1911, 1921, 1931, 1941, 1951]); a_.tick_params(axis="x", labelsize=9.5)
    a_.grid(axis="x", visible=False); a_.set_xlabel("Año de fundación", fontsize=9.5, color=SUAVE)
ax[0].legend(loc="upper left", frameon=False, fontsize=10, handlelength=3)

# ---- tercer panel: lo que contó cada censo ----
tot = {int(r["censo"]): int(r["establecimientos"]) for r in csv.DictReader(open(sys.argv[2], encoding="utf-8"))}
f54 = {}
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    if r["censo"] != "1954": continue
    p = r["anio_fundacion"]; k = "sin fecha" if p == "Indeterminado" else "1951-1954" if p in ("1951-1953", "1954") else "hasta 1950"
    f54[k] = f54.get(k, 0) + int(r["establecimientos"])
assert sum(f54.values()) == tot[1954]
x = [0, 1, 2, 3.25]; c3 = ax[2]
for xi, a in zip(x[:3], (1946, 1948, 1950)):
    c3.bar(xi, tot[a], 0.72, color="#6E6E6E"); c3.text(xi, tot[a] + 2500, num(tot[a]), ha="center", fontsize=9.5)
base = 0
for k, col in (("hasta 1950", "#6E6E6E"), ("sin fecha", "#C9C9C9"), ("1951-1954", BORDO)):
    c3.bar(x[3], f54[k], 0.72, bottom=base, color=col, edgecolor="white", linewidth=1.2)
    if k != "sin fecha": c3.text(x[3] + 0.47, base + f54[k] / 2, f"{num(f54[k])}\nfundados\n{k}", ha="left", va="center", fontsize=9, linespacing=1.15)
    base += f54[k]
c3.text(x[3], tot[1954] + 2500, num(tot[1954]), ha="center", fontsize=9.5)
c3.set_xticks(x); c3.set_xticklabels(["1946", "1948", "1950", "1954"], fontsize=9.5); c3.set_xlim(-0.6, 5.1); c3.set_ylim(0, 175000)
c3.yaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v))); c3.grid(axis="x", visible=False)
c3.set_title("Establecimientos contados\npor cada censo"); c3.set_xlabel("Censo industrial", fontsize=9.5, color=SUAVE)

fig.text(0.012, 0.97, "Establecimientos industriales: año de fundación y recuento de cada censo, 1935-1954", fontsize=13.5, fontweight="bold", ha="left", va="top")
fig.text(0.012, 0.915, "Censos industriales de 1935 a 1954. Cada censo registra los establecimientos activos y, salvo los de 1948 y 1950, el período en que se fundaron", fontsize=10.5, color=SUAVE, ha="left", va="top")
fig.text(0.99, 0.012, "Fuente: elaboración propia con datos de los censos industriales de 1935, 1946, 1950 (con cotejo de 1948) y 1954 (INDEC). Establecimientos del período divididos por sus años; sin los fundados antes de 1901 ni,\n"
         "en los dos primeros paneles, los de fundación indeterminada (en gris claro en el tercero). El dato de 1954 cubre hasta la fecha del censo. Cada censo cuenta solo a los que seguían activos. El censo de 1954\n"
         "se hizo con empadronamiento previo: registra 94.913 establecimientos fundados hasta 1950, contra 83.370 contados por el censo de 1950.",
         fontsize=8.0, color=SUAVE, ha="right", va="bottom", linespacing=1.35)
fig.savefig(sys.argv[3] + "/fig18_establecimientos_por_anio_de_fundacion.png", dpi=300, facecolor="white"); print("Listo")
