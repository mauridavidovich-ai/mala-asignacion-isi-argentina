# Producto por ocupado según el tamaño del establecimiento: Argentina (1963 y 1973, a precios constantes)
# y Japón (1955, 1962 y 1966, miles de yenes de 1975 por trabajador; Kaneda, 1980, tabla 11, p. 60).
# Uso: python 40_producto_por_ocupado_por_tamanio_argentina_y_japon.py datos/cne1963_escala_ocupacion.csv
#        datos/cne1974_division_tamanio.csv datos/japon_kaneda1980_tabla11_valor_agregado_por_trabajador.csv carpeta_de_salida
# La fila de 1966 de Japón no es comparable en la clase más chica ni en el promedio: desde 1963 esa clase incluye
# a los establecimientos de 1 a 3 trabajadores (asterisco de la fuente).
import sys, os, pandas as pd
f63, f73, fjp, out = sys.argv[1:5]; os.makedirs(out, exist_ok=True)
NOM = ["Hasta 5", "6 a 10", "11 a 50", "51 a 100", "Más de 100"]
# Deflactor implícito del valor agregado manufacturero, GGDC 10-Sector Database (Timmer, de Vries y de Vries, 2015):
# valor agregado a precios corrientes sobre valor agregado a precios de 2005; 1973 sobre 1963 = 9,199769.
DEFL = 9.199769
a = pd.read_csv(f63); a = a[a.codigo_escala != 99].copy()
# el cuadro de valor agregado de 1963 cubre menos establecimientos que el de personal: se ajusta el personal fila por fila
a["pers_aj"] = a.personal_total * a.establecimientos_cuadro14 / a.establecimientos_cuadro5
g = a.groupby("clase").agg(pers=("personal_total", "sum"), pers_aj=("pers_aj", "sum"), va=("valor_agregado", "sum"))
g["va"] = g.va / 100.0   # miles de m$n a miles de pesos ley 18.188
b = pd.read_csv(f73)
h = b.groupby("clase").agg(pers=("personal_total", "sum"), va=("valor_agregado_neto_impuestos_internos", "sum"))
r = pd.DataFrame({"va_por_ocupado_1963": g.va / g.pers_aj, "va_por_ocupado_1963_sin_ajustar": g.va / g.pers, "va_por_ocupado_1973": h.va / h.pers})
r.loc[6] = [g.va.sum() / g.pers_aj.sum(), g.va.sum() / g.pers.sum(), h.va.sum() / h.pers.sum()]
r.index = NOM + ["Total"]
r["relativo_1963"] = r.va_por_ocupado_1963 / r.va_por_ocupado_1963["Total"]
r["relativo_1973"] = r.va_por_ocupado_1973 / r.va_por_ocupado_1973["Total"]
r["tasa_anual_real_pct"] = 100 * ((r.va_por_ocupado_1973 / r.va_por_ocupado_1963 / DEFL) ** 0.1 - 1)
r["tasa_anual_real_sin_ajustar_pct"] = 100 * ((r.va_por_ocupado_1973 / r.va_por_ocupado_1963_sin_ajustar / DEFL) ** 0.1 - 1)
print("Argentina, 1963-1973"); print(r.round(3).to_string())
r.round(4).to_csv(f"{out}/argentina_va_por_ocupado_por_tamanio_1963_1973.csv")
j = pd.read_csv(fjp).set_index("anio").T
j["relativo_1955"] = j[1955] / j.loc["promedio", 1955]; j["relativo_1962"] = j[1962] / j.loc["promedio", 1962]
j["tasa_anual_real_1955_1962_pct"] = 100 * ((j[1962] / j[1955]) ** (1 / 7) - 1)
j["tasa_anual_real_1955_1966_pct"] = 100 * ((j[1966] / j[1955]) ** (1 / 11) - 1)
print("\nJapón, 1955-1962 (base comparable) y 1955-1966"); print(j.round(3).to_string())
j.round(4).to_csv(f"{out}/japon_va_por_trabajador_por_tamanio_1955_1966.csv")
