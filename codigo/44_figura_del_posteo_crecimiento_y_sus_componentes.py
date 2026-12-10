# -*- coding: utf-8 -*-
# Gráfico de motivación del posteo de Substack (no está en el paper).
# Crecimiento anual del producto por ocupado, 1954-1974, y sus tres componentes, para Argentina, España e Italia.
# Los valores son los de la tabla A2 del paper (Penn World Table 10.0; Feenstra, Inklaar y Timmer, 2015).
# Uso: python codigo/44_figura_del_posteo_crecimiento_y_sus_componentes.py figuras
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

out = sys.argv[1] if len(sys.argv) > 1 else "."
BORDO, TEXTO, SUAVE = "#940028", "#111111", "#555555"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 11, "axes.edgecolor": "none",
    "axes.grid": True, "grid.color": "#E6E6E6", "grid.linewidth": 0.8, "axes.axisbelow": True,
    "xtick.color": TEXTO, "ytick.color": SUAVE, "xtick.major.size": 0, "ytick.major.size": 0, "text.color": TEXTO})
coma = lambda v, d=1: f"{v:.{d}f}".replace(".", ",")

paises = ["Argentina", "España", "Italia"]
# Tabla A2 del paper, puntos porcentuales por año, 1954-1974
capital = [2.02, 2.14, 2.43]
educacion = [0.31, 0.38, 0.46]
eficiencia = [0.10, 3.08, 2.73]
total = [2.44, 5.60, 5.62]

fig, ax = plt.subplots(figsize=(7.2, 4.5)); fig.subplots_adjust(left=0.09, right=0.97, top=0.95, bottom=0.2)
x = range(len(paises)); ancho = 0.5
b1 = ax.bar(x, capital, ancho, color="#B3B3B3", edgecolor="white", linewidth=2, label="Capital (máquinas, edificios)")
b2 = ax.bar(x, educacion, ancho, bottom=capital, color="#6E6E6E", edgecolor="white", linewidth=2, label="Educación de los trabajadores")
base3 = [c + e for c, e in zip(capital, educacion)]
b3 = ax.bar(x, eficiencia, ancho, bottom=base3, color=BORDO, edgecolor="white", linewidth=2, label="Eficiencia (productividad total)")
for i in x:
    ax.text(i, capital[i] / 2, coma(capital[i]), ha="center", va="center", fontsize=10, color=TEXTO)
    if eficiencia[i] > 0.6:
        ax.text(i, base3[i] + eficiencia[i] / 2, coma(eficiencia[i]), ha="center", va="center", fontsize=10, color="white")
    else:
        ax.annotate(coma(eficiencia[i]), (i + ancho / 2, base3[i] + eficiencia[i] / 2), xytext=(6, 0),
                    textcoords="offset points", ha="left", va="center", fontsize=10, color=TEXTO)
    ax.text(i, total[i] + 0.12, coma(total[i]) + " % por año", ha="center", va="bottom", fontsize=10.5, fontweight="bold")
ax.set_xticks(list(x)); ax.set_xticklabels(paises, fontsize=11.5)
ax.set_ylim(0, 6.6); ax.set_xlim(-0.6, 2.6); ax.grid(axis="x", visible=False)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: coma(v, 0)))
ax.set_ylabel("Puntos porcentuales por año, 1954-1974", fontsize=10, color=SUAVE)
fig.legend(loc="lower center", ncol=3, frameon=False, fontsize=9.5, handlelength=1.4, bbox_to_anchor=(0.53, 0.01))
destino = out + "/figura_posteo_crecimiento_y_sus_componentes.png"
fig.savefig(destino, dpi=300, facecolor="white"); plt.close(fig)
print("Listo:", destino, "| suma de componentes:", [round(a + b + c, 2) for a, b, c in zip(capital, educacion, eficiencia)], "| total:", total)
