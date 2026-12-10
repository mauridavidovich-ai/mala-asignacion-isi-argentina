# 37. Figura 3 del cuerpo: prima salarial por tamanio que deduce el modelo frente a la medida con salarios, y proporcion de establecimientos frenados, por censo.
# Linea llena: reparto del empleo con cortes en 50 y 500 personas (1935-1973). Linea de rayas: cortes en 50 y 100, los unicos que permite el censo de 1985 (1973-1984).
# Uso: python 37_figura_del_modelo.py modelo_prima_y_freno_implicitos_por_censo.csv figura3_modelo_prima_y_freno.png
import sys, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.ticker
f, out = sys.argv[1], sys.argv[2]
plt.rcParams.update({"font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "legend.fontsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.spines.top": False, "axes.spines.right": False,
                     "xtick.direction": "out", "ytick.direction": "out", "legend.frameon": False, "axes.titlelocation": "left", "axes.titleweight": "regular", "savefig.dpi": 400, "savefig.bbox": "tight"})
R = pd.read_csv(f); AZUL, GRIS, GRIS_T, NEGRO = "#1f4e79", "#9aa5b1", "#6b7682", "#222222"
def series(cal, col):
    r = R[R.calibracion == cal].set_index("censo")[col]
    return [1935, 1946, 1954, 1963, 1973], [r[str(a)] for a in (1935, 1946, 1954, 1963, 1973)], [1973, 1984], [r["1973 con los cortes de 1984"], r["1984"]]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.3, 2.6), gridspec_kw=dict(wspace=0.34))
for ax, col in ((ax1, "prima_implicita"), (ax2, "proporcion_frenada")):
    for cal, c, lw, ms, z in (("escala 0,80", GRIS, 1.2, 3.5, 2), ("escala 0,71", AZUL, 2.0, 4.5, 3)):
        x1, y1, x2, y2 = series(cal, col)
        ax.plot(x1, y1, color=c, lw=lw, marker="o", ms=ms, zorder=z); ax.plot(x2, y2, color=c, lw=lw, ls=(0, (3, 2)), marker="s", ms=ms, mfc="white", mew=lw * 0.7, zorder=z)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _, d=(2 if col == "prima_implicita" else 1): f"{v:.{d}f}".replace(".", ",")))
    ax.set_xticks([1935, 1946, 1954, 1963, 1973, 1984]); ax.set_xlim(1931, 1988); ax.set_xlabel("Censo")
med, = ax1.plot([1973, 1984], [0.16, 0.23], ls="none", marker="D", ms=9.5, mfc="none", mec=NEGRO, mew=1.5, zorder=5)
ax1.set_ylim(0, 0.34); ax1.set_ylabel("Elasticidad del salario al tamaño"); ax1.set_title("Prima salarial por tamaño")
ax1.legend([med], ["medida con salarios"], loc="upper left", handletextpad=0.3, borderaxespad=0.2)
ax1.text(1935, 0.218, "modelo, escala 0,71", color=AZUL, fontsize=8, va="center"); ax1.text(1935, 0.112, "modelo, escala 0,80", color=GRIS_T, fontsize=8, va="center")
ax2.set_ylim(0, 0.75); ax2.set_ylabel("Proporción de establecimientos"); ax2.set_title("Establecimientos frenados en 50 personas")
ax2.text(1950, 0.63, "cortes en 50 y 500", color=AZUL, fontsize=8, va="center", ha="center"); ax2.text(1975, 0.14, "cortes en\n50 y 100", color=AZUL, fontsize=8, va="center", ha="center")
fig.savefig(out); print("guardada", out)
