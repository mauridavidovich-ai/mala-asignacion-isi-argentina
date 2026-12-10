# -*- coding: utf-8 -*-
# Figuras 1 y 2 del paper (las otras salen de los pasos 13 a 15).
# Figura 1: valor agregado por ocupado según el tamaño del establecimiento (tabla del paso 8) y Estados Unidos 1972.
# Figura 2: empleo, establecimientos y tamaño medio, 1935-1993 (BIICA, tabla 30 del paso 12).
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
us = json.load(open(sys.argv[1])); out = sys.argv[2]
BORDO, TEXTO, SUAVE = "#940028", "#111111", "#555555"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 11, "axes.edgecolor": "none",
    "axes.grid": True, "grid.color": "#E6E6E6", "grid.linewidth": 0.8, "axes.axisbelow": True,
    "xtick.color": SUAVE, "ytick.color": SUAVE, "xtick.major.size": 0, "ytick.major.size": 0, "text.color": TEXTO})
coma = lambda d: FuncFormatter(lambda v, _: f"{v:.{d}f}".replace(".", ","))

clases = ["Hasta 5", "6 a 10", "11 a 50", "51 a 100", "Más de 100"]
perfil = {"1963": [0.48, 0.61, 0.88, 1.12, 1.34], "1973": [0.35, 0.51, 0.70, 0.99, 1.39],
          "1984": [0.26, 0.34, 0.58, 0.90, 1.61], "1993 (aproximado)": [0.47, 0.68, 0.95, 1.17, 1.26]}
estilo = {"1963": dict(color=BORDO, lw=2, marker="o", ms=5.5), "1973": dict(color="#111111", lw=2, marker="o", ms=5.5),
          "1984": dict(color="#6E6E6E", lw=2, ls=(0, (4, 2)), marker="o", ms=5.5),
          "1993 (aproximado)": dict(color="#B3B3B3", lw=2, ls=(0, (1, 1.5)), marker="o", ms=5.5)}
fig, ax = plt.subplots(figsize=(7.2, 4.5)); fig.subplots_adjust(left=0.08, right=0.97, top=0.97, bottom=0.26)
ax.axhline(1, color="#BDBDBD", lw=1)
for k, v in perfil.items(): ax.plot(clases, v, label="Argentina, " + k, **estilo[k])
ax.plot(clases, us["1972"]["rel"], color=BORDO, lw=1.6, ls=(0, (6, 2, 1, 2)), marker="s", ms=5.5, mfc="white", mew=1.4, label="Estados Unidos, 1972")
ax.set_ylim(0.15, 1.75); ax.yaxis.set_major_formatter(coma(1)); ax.grid(axis="x", visible=False)
ax.set_xlabel("Ocupados por establecimiento", fontsize=10, color=SUAVE); ax.set_ylabel("Promedio de cada censo = 1", fontsize=10, color=SUAVE)
fig.legend(loc="lower center", ncol=3, frameon=False, fontsize=9.5, handlelength=3, bbox_to_anchor=(0.52, 0.0))
fig.savefig(out + "/figura1_valor_agregado_por_tamanio.png", dpi=300, facecolor="white"); plt.close(fig)

censos = [1935, 1946, 1953, 1963, 1973, 1984, 1993]
est = [36993, 72180, 121237, 124379, 125849, 107992, 90088]; ocu = [455378, 998830, 1135937, 1262457, 1523869, 1377668, 1007909]
ind = lambda v: [100 * x / v[0] for x in v]; tam = [o / e for o, e in zip(ocu, est)]
fig, ax = plt.subplots(figsize=(7.2, 4.3)); fig.subplots_adjust(left=0.08, right=0.97, top=0.97, bottom=0.2)
ax.axhline(100, color="#BDBDBD", lw=1)
ax.plot(censos, ind(ocu), color="#111111", lw=2, marker="o", ms=5.5, label="Ocupados")
ax.plot(censos, ind(est), color="#6E6E6E", lw=2, ls=(0, (4, 2)), marker="o", ms=5.5, label="Establecimientos")
ax.plot(censos, ind(tam), color=BORDO, lw=2, marker="o", ms=5.5, label="Ocupados por establecimiento")
ax.set_xticks(censos); ax.set_ylim(50, 370); ax.grid(axis="x", visible=False); ax.set_ylabel("1935 = 100", fontsize=10, color=SUAVE)
fig.legend(loc="lower center", ncol=3, frameon=False, fontsize=9.5, handlelength=3, bbox_to_anchor=(0.52, 0.0))
fig.savefig(out + "/figura2_empleo_establecimientos_tamanio.png", dpi=300, facecolor="white"); plt.close(fig)
print("Listo", [round(x, 1) for x in tam])

# Figura del paper con Argentina frente a Estados Unidos (misma información que la figura 15, en formato de una columna)
plt.rcParams.update({"font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold", "axes.titlelocation": "left"})
censos = [1935, 1946, 1953, 1963, 1973, 1984, 1993]; tam_arg = [12.3, 13.8, 9.4, 10.2, 12.1, 12.8, 11.2]; a_eeuu = ["1963", "1967", "1972"]
chicos = {1935: 19.5, 1946: 17.9, 1963: 29.8, 1973: 21.7, 1984: 21.7, 1993: 23.4}; grandes = {1935: 47.4, 1946: 47.0, 1963: 41.3, 1973: 49.4, 1984: 43.7}
ARG = dict(color=BORDO, lw=1.8, marker="o", ms=4.5, label="Argentina"); EEUU = dict(color="#8C8C8C", lw=1.8, ls=(0, (4, 2)), marker="s", ms=4.5, label="Estados Unidos")
fig, ax = plt.subplots(1, 3, figsize=(7.6, 3.3)); fig.subplots_adjust(left=0.055, right=0.985, top=0.86, bottom=0.2, wspace=0.27)
xe = [int(a) for a in a_eeuu]
ax[0].plot(censos, tam_arg, **ARG); ax[0].plot(xe, [us[a]["mean_size"] for a in a_eeuu], **EEUU); ax[0].set_title("Ocupados por\nestablecimiento"); ax[0].set_ylim(0, 70)
ax[1].plot(list(chicos), list(chicos.values()), **ARG); ax[1].plot(xe, [us[a]["share_le9"] for a in a_eeuu], **EEUU); ax[1].set_title("Empleo en establecimientos\nde hasta 10 ocupados (%)"); ax[1].set_ylim(0, 40)
ax[2].plot(list(grandes), list(grandes.values()), **ARG); ax[2].plot(xe, [us[a]["share_100"] for a in a_eeuu], **EEUU); ax[2].set_title("Empleo en establecimientos\nde más de 100 ocupados (%)"); ax[2].set_ylim(0, 90)
for a, (ya, ye) in zip(ax, ((12.1, us["1972"]["mean_size"]), (21.7, us["1972"]["share_le9"]), (49.4, us["1972"]["share_100"]))):
    a.annotate(f"{ya:.0f}", (1973, ya), xytext=(0, 6), textcoords="offset points", ha="center", fontsize=8.5)
    a.annotate(f"{ye:.0f}", (1972, ye), xytext=(7, -3), textcoords="offset points", ha="left", fontsize=8.5)
    a.set_xlim(1931, 1997); a.set_xticks([1935, 1946, 1963, 1973, 1984, 1993]); a.tick_params(axis="x", labelsize=7.5, rotation=45); a.grid(axis="x", visible=False)
h, l = ax[0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=2, frameon=False, fontsize=9, handlelength=3, bbox_to_anchor=(0.5, -0.01))
fig.savefig(out + "/figura2_tamanio_argentina_eeuu.png", dpi=300, facecolor="white"); plt.close(fig)
