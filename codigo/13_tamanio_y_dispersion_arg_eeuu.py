# -*- coding: utf-8 -*-
# Figuras 15 y 16: tamaño de los establecimientos y dispersión de la productividad
# por tamaño, Argentina y Estados Unidos.
# Argentina: valores de las tablas ya calculadas (BIICA, censos de 1935 a 1994).
# Estados Unidos: us_stats.json, calculado por us_parse.py con los archivos
#   SIZ63MOD, SIZ67MOD y SIZ72MOD (Harvard Dataverse, doi:10.7910/DVN/QAWUV5).
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

us = {int(k): v for k, v in json.load(open(sys.argv[1])).items()}
out = sys.argv[2]

BORDO, GRIS, TEXTO, SUAVE = "#940028", "#8C8C8C", "#111111", "#555555"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 11, "axes.edgecolor": "none",
    "axes.grid": True, "grid.color": "#E6E6E6", "grid.linewidth": 0.8, "axes.axisbelow": True,
    "xtick.color": SUAVE, "ytick.color": SUAVE, "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.titlesize": 11.5, "axes.titleweight": "bold", "axes.titlelocation": "left", "text.color": TEXTO})
coma = lambda dec: FuncFormatter(lambda v, _: f"{v:.{dec}f}".replace(".", ","))
ARG = dict(color=BORDO, lw=2, marker="o", ms=6, label="Argentina")
EEUU = dict(color=GRIS, lw=2, ls=(0, (4, 2)), marker="s", ms=6, label="Estados Unidos")

def marco(fig, titulo, subtitulo, fuente):
    fig.text(0.012, 0.965, titulo, fontsize=14, fontweight="bold", ha="left", va="top")
    fig.text(0.012, 0.905, subtitulo, fontsize=11, color=SUAVE, ha="left", va="top")
    fig.text(0.988, 0.012, fuente, fontsize=8.5, color=SUAVE, ha="right", va="bottom", linespacing=1.35)
    h, l = fig.axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower left", bbox_to_anchor=(0.012, 0.10), ncol=2, frameon=False, fontsize=10.5, handlelength=3)

# ---------------- Figura 15: tamaño de los establecimientos ----------------
censos = [1935, 1946, 1953, 1963, 1973, 1984, 1993]
tam_arg = [12.3, 13.8, 9.4, 10.2, 12.1, 12.8, 11.2]                       # BIICA: ocupados por establecimiento
a_eeuu = [1963, 1967, 1972]
chicos_arg = {1935: 19.5, 1946: 17.9, 1963: 29.8, 1973: 21.7, 1984: 21.7, 1993: 23.4}   # empleo en hasta 10
grandes_arg = {1935: 47.4, 1946: 47.0, 1963: 41.3, 1973: 49.4, 1984: 43.7}             # empleo en más de 100

fig, ax = plt.subplots(1, 3, figsize=(10.5, 4.6))
fig.subplots_adjust(left=0.05, right=0.985, top=0.74, bottom=0.29, wspace=0.24)
ax[0].plot(censos, tam_arg, **ARG); ax[0].plot(a_eeuu, [us[a]["mean_size"] for a in a_eeuu], **EEUU)
ax[0].set_title("Ocupados por establecimiento"); ax[0].set_ylim(0, 70)
ax[0].annotate("12", (1973, 12.1), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=10)
ax[0].annotate("58", (1972, us[1972]["mean_size"]), xytext=(9, -3), textcoords="offset points", ha="left", fontsize=10)
ax[1].plot(list(chicos_arg), list(chicos_arg.values()), **ARG); ax[1].plot(a_eeuu, [us[a]["share_le9"] for a in a_eeuu], **EEUU)
ax[1].set_title("Empleo en establecimientos\nde hasta 10 ocupados (%)"); ax[1].set_ylim(0, 40)
ax[1].annotate("22", (1973, 21.7), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=10)
ax[1].annotate("3", (1972, us[1972]["share_le9"]), xytext=(9, -3), textcoords="offset points", ha="left", fontsize=10)
ax[2].plot(list(grandes_arg), list(grandes_arg.values()), **ARG); ax[2].plot(a_eeuu, [us[a]["share_100"] for a in a_eeuu], **EEUU)
ax[2].set_title("Empleo en establecimientos\nde más de 100 ocupados (%)"); ax[2].set_ylim(0, 90)
ax[2].annotate("49", (1973, 49.4), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=10)
ax[2].annotate("75", (1972, us[1972]["share_100"]), xytext=(9, -3), textcoords="offset points", ha="left", fontsize=10)
for a in ax:
    a.set_xlim(1931, 1997); a.set_xticks([1935, 1946, 1963, 1973, 1984, 1993]); a.tick_params(axis="x", labelsize=9.5)
    a.grid(axis="x", visible=False)
marco(fig, "Tamaño de los establecimientos industriales: Argentina y Estados Unidos",
      "Industria manufacturera. Argentina, censos de 1935 a 1993; Estados Unidos, 1963, 1967 y 1972",
      "Fuente: elaboración propia con datos de la BIICA (Kulfas y Salles, 2018), los censos industriales y económicos (INDEC) y el Census of Manufactures\n"
      "de Estados Unidos. Argentina cuenta todo el personal ocupado (obreros en 1935 y 1946); Estados Unidos, solo empleados, con cortes en 9 y 100.\n"
      "El censo argentino de 1994 no permite el corte en 100 ocupados.")
fig.savefig(out + "/fig15_tamanio_establecimientos_arg_eeuu.png", dpi=300, facecolor="white"); plt.close(fig)

# ---------------- Figura 16: dispersión de la productividad por tamaño ----------------
clases = ["Hasta 5", "6-10", "11-50", "51-100", "Más de 100"]
perfil_arg = {1963: [0.48, 0.61, 0.88, 1.12, 1.34], 1973: [0.35, 0.51, 0.70, 0.99, 1.39]}
desvio_arg = {1963: 0.398, 1973: 0.513, 1984: 0.687, 1993: 0.340}

fig, ax = plt.subplots(1, 3, figsize=(10.5, 4.6), gridspec_kw={"width_ratios": [1.2, 1.2, 0.85]})
fig.subplots_adjust(left=0.05, right=0.985, top=0.74, bottom=0.29, wspace=0.24)
for a, (aa, au) in zip(ax[:2], [(1963, 1963), (1973, 1972)]):
    a.axhline(1, color="#BDBDBD", lw=1)
    a.plot(clases, perfil_arg[aa], **ARG); a.plot(clases, us[au]["rel"], **EEUU)
    a.set_title(f"Valor agregado por ocupado\n{aa}" + ("" if aa == au else f" (Estados Unidos: {au})"))
    a.set_ylim(0.25, 1.65); a.set_yticks([0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6]); a.set_xlim(-0.35, 4.45); a.yaxis.set_major_formatter(coma(1)); a.tick_params(axis="x", labelsize=9); a.grid(axis="x", visible=False)
    a.set_xlabel("Ocupados por establecimiento", fontsize=9.5, color=SUAVE)
ax[2].plot(list(desvio_arg), list(desvio_arg.values()), **ARG); ax[2].plot(a_eeuu, [us[a]["sd_log"] for a in a_eeuu], **EEUU)
for k, v in desvio_arg.items():
    ax[2].annotate(f"{v:.2f}".replace(".", ","), (k, v), xytext=(0, -17 if k == 1993 else 9), textcoords="offset points", ha="center", fontsize=10)
ax[2].annotate("0,10", (1972, us[1972]["sd_log"]), xytext=(9, -3), textcoords="offset points", ha="left", fontsize=10)
ax[2].set_title("Dispersión entre tamaños\n(desvío del logaritmo)"); ax[2].set_ylim(0, 0.85); ax[2].yaxis.set_major_formatter(coma(1))
ax[2].set_xlim(1959, 1997); ax[2].set_xticks([1963, 1973, 1984, 1993]); ax[2].tick_params(axis="x", labelsize=9.5); ax[2].grid(axis="x", visible=False)
marco(fig, "Productividad según el tamaño del establecimiento: Argentina y Estados Unidos",
      "Industria manufacturera. Valor agregado por ocupado, con el promedio de cada país igual a 1, y su dispersión entre tamaños",
      "Fuente: elaboración propia con datos de los censos económicos de 1963, 1974, 1985 y 1994 (INDEC) y del Census of Manufactures de Estados Unidos.\n"
      "Desvío del logaritmo del valor agregado por ocupado entre cinco clases de tamaño, ponderado por empleo. Estados Unidos: clases de 1 a 4, 5 a 9, 10 a 49, 50 a 99 y 100 y más empleados.")
fig.savefig(out + "/fig16_dispersion_por_tamanio_arg_eeuu.png", dpi=300, facecolor="white"); plt.close(fig)
print("Listo")
