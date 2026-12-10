# -*- coding: utf-8 -*-
# Figura 17: distribución del tamaño de los establecimientos y su dispersión,
# Argentina y Estados Unidos. Lee tamanio_stats.json (lo escribe tamanio_dispersion.py).
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

s = json.load(open(sys.argv[1])); out = sys.argv[2]
BORDO, GRIS, TEXTO, SUAVE = "#940028", "#8C8C8C", "#111111", "#555555"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 11, "axes.edgecolor": "none",
    "axes.grid": True, "grid.color": "#E6E6E6", "grid.linewidth": 0.8, "axes.axisbelow": True,
    "xtick.color": SUAVE, "ytick.color": SUAVE, "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.titlesize": 11.5, "axes.titleweight": "bold", "axes.titlelocation": "left", "text.color": TEXTO})
num = lambda v, d=0: f"{v:.{d}f}".replace(".", ",")
clases = ["Hasta 5", "6-10", "11-50", "51-100", "Más de 100"]
fig, ax = plt.subplots(2, 2, figsize=(9.5, 8.2))
fig.subplots_adjust(left=0.06, right=0.985, top=0.86, bottom=0.135, wspace=0.2, hspace=0.48)

x = np.arange(5); w = 0.38
for a, clave, titulo in ((ax[0, 0], "est_pct", "Establecimientos según su tamaño (%)"),
                         (ax[0, 1], "pers_pct", "Empleo según el tamaño del establecimiento (%)")):
    ar = s["Argentina 1973"]["cinco"][clave]; eu = s["Estados Unidos 1972"]["cinco"][clave]
    a.bar(x - w / 2 - 0.015, ar, w, color=BORDO, label="Argentina, 1973")
    a.bar(x + w / 2 + 0.015, eu, w, color=GRIS, label="Estados Unidos, 1972")
    for i in range(5):
        a.text(x[i] - w / 2 - 0.015, ar[i] + 1.5, num(ar[i]), ha="center", va="bottom", fontsize=9.5)
        a.text(x[i] + w / 2 + 0.015, eu[i] + 1.5, num(eu[i]), ha="center", va="bottom", fontsize=9.5)
    a.set_xticks(x); a.set_xticklabels(clases, fontsize=9.5); a.set_ylim(0, 88); a.set_title(titulo)
    a.grid(axis="x", visible=False); a.set_xlabel("Ocupados por establecimiento", fontsize=9.5, color=SUAVE)
ax[0, 0].legend(loc="upper right", frameon=False, fontsize=10)

ARG = dict(color=BORDO, lw=2, marker="o", ms=6, label="Argentina, personal ocupado")
OBR = dict(color=BORDO, lw=2, ls=(0, (1, 1.2)), marker="o", ms=6, mfc="white", mew=1.6, label="Argentina, obreros (1935 y 1946)")
EEUU = dict(color=GRIS, lw=2, ls=(0, (4, 2)), marker="s", ms=6, label="Estados Unidos, empleados")
for a, clave, titulo in ((ax[1, 0], "desvio_por_establecimientos", "Dispersión del tamaño entre establecimientos\n(desvío del logaritmo)"),
                         (ax[1, 1], "desvio_por_empleo", "Dispersión del tamaño ponderada por empleo\n(desvío del logaritmo)")):
    ao = [1935, 1946]; yo = [s[f"Argentina {k}"]["cuatro"][clave] for k in ao]
    aa = [1963, 1973, 1984]; ya = [s[f"Argentina {k}"]["cuatro"][clave] for k in aa]
    ue = [1963, 1967, 1972]; yu = [s[f"Estados Unidos {k}"]["cuatro"][clave] for k in ue]
    a.plot(ao, yo, **OBR); a.plot(aa, ya, **ARG); a.plot(ue, yu, **EEUU)
    arriba = ya[0] > yu[0]
    for k, v in zip(ao + aa, yo + ya): a.annotate(num(v, 2), (k, v), xytext=(0, 9 if arriba else -17), textcoords="offset points", ha="center", fontsize=9.5)
    for k, v in ((1963, yu[0]), (1972, yu[2])): a.annotate(num(v, 2), (k, v), xytext=(0, -17 if arriba else 9), textcoords="offset points", ha="center", fontsize=9.5)
    a.set_ylim(0, 2.4); a.set_xlim(1930, 1989); a.set_xticks([1935, 1946, 1963, 1973, 1984]); a.tick_params(axis="x", labelsize=9.5)
    a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: num(v, 1))); a.set_title(titulo); a.grid(axis="x", visible=False)
ax[1, 1].legend(loc="lower left", frameon=False, fontsize=9.5, handlelength=3)

fig.text(0.012, 0.975, "Distribución del tamaño de los establecimientos industriales: Argentina y Estados Unidos", fontsize=13.5, fontweight="bold", ha="left", va="top")
fig.text(0.012, 0.938, "Industria manufacturera. Arriba, Argentina en 1973 y Estados Unidos en 1972; abajo, dispersión del tamaño en cada censo, 1935-1984", fontsize=10.5, color=SUAVE, ha="left", va="top")
fig.text(0.988, 0.012, "Fuente: elaboración propia con datos de los censos industriales de 1935 y 1946, los censos económicos de 1963, 1974 y 1985 (INDEC) y el Census of Manufactures de Estados Unidos.\n"
         "Abajo: desvío del logaritmo del tamaño medio de cuatro clases (hasta 10, 11 a 50, 51 a 100 y más de 100), ponderado por establecimientos o por empleo. Los censos de 1935 y 1946\n"
         "clasifican por obreros y no incluyen los establecimientos sin personal obrero; desde 1963 se cuenta todo el personal. Estados Unidos cuenta empleados, con cortes en 9, 49 y 99.",
         fontsize=8.0, color=SUAVE, ha="right", va="bottom", linespacing=1.35)
fig.savefig(out + "/fig17_distribucion_del_tamanio_arg_eeuu.png", dpi=300, facecolor="white"); print("Listo")
