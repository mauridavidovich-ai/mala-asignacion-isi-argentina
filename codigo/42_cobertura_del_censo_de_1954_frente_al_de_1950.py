# ¿Cuanto del salto de establecimientos entre los censos industriales de 1950 y 1954 es cobertura?
# (a) cota inferior de los establecimientos que ya existian en 1950 y ese censo no conto, con el cuadro de anio de fundacion de 1954 y la supervivencia 1946-1954;
# (b) peso de los establecimientos jovenes en cada censo, en establecimientos y en obreros.
# Uso: python 42_cobertura_del_censo_de_1954_frente_al_de_1950.py datos/censos_1935_1946_1954_anio_fundacion.csv carpeta_de_salida
import sys, os, numpy as np, pandas as pd
ff, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 220); pd.set_option("display.max_colwidth", 60)
F = pd.read_csv(ff); c54 = F[F.censo == 1954].set_index("anio_fundacion"); c46 = F[F.censo == 1946].set_index("anio_fundacion"); c35 = F[F.censo == 1935].set_index("anio_fundacion")
E50, O50 = 83370, 923824          # censo de 1950 (31-12-1950): establecimientos y obreros, total del pais (introduccion del censo)
E46 = c46.establecimientos.sum(); E54 = c54.establecimientos.sum(); O54 = c54.obreros.sum()
viejas = ["Hasta 1850", "1851-1870", "1871-1890", "1891-1900", "1901-1910", "1911-1920", "1921-1925", "1926-1930", "1931-1935", "1936-1940", "1941-1945"]
pre51 = viejas + ["1946-1950"]; nuevas = ["1951-1953", "1954"]
e_pre51, o_pre51 = c54.loc[pre51, "establecimientos"].sum(), c54.loc[pre51, "obreros"].sum(); e_nuevas, o_nuevas = c54.loc[nuevas, "establecimientos"].sum(), c54.loc[nuevas, "obreros"].sum(); e_ind, o_ind = c54.loc["Indeterminado", ["establecimientos", "obreros"]]
print(f"1954: total {E54} est., {O54} obreros ({O54 / E54:.2f} por est.) | fundados hasta 1950: {e_pre51} est., {o_pre51} obr. ({o_pre51 / e_pre51:.2f}) | 1951-54: {e_nuevas} est., {o_nuevas} obr. ({o_nuevas / e_nuevas:.2f}) | sin fecha: {e_ind}, {o_ind}")
print(f"1950: {E50} est., {O50} obreros ({O50 / E50:.2f} por est.) | salto 1950-54: {E54 - E50} est.")
# (a) supervivencia 1946 -> 1954 (cota superior, porque 1954 tiene mas cobertura): fundados hasta 1945 presentes en 1954 sobre el total de 1946, con y sin los de fecha indeterminada
filas = []
for nom, sobrev in (("solo con fecha", c54.loc[viejas, "establecimientos"].sum()), ("mas todos los sin fecha", c54.loc[viejas, "establecimientos"].sum() + e_ind)):
    s = sobrev / E46; h = -np.log(s) / 7.58; s5054 = np.exp(-h * 3.58); quedan = E50 * s5054; no_contados = e_pre51 - quedan
    filas.append(dict(supuesto=nom, sobreviven_de_1946=sobrev, supervivencia_1946_54=s, salida_anual=h, supervivencia_1950_54=s5054, quedan_de_los_de_1950=quedan, no_contados_en_1950_minimo=no_contados, parte_del_salto=no_contados / (E54 - E50), parte_de_los_fundados_hasta_1950=no_contados / e_pre51))
A = pd.DataFrame(filas); print(A.round(3).T.to_string()); A.to_csv(os.path.join(out, "cobertura_cota_de_no_contados_en_1950.csv"), index=False)
# por camada vieja: supervivencia observada 1946 -> 1954
for k in ("1901-1910", "1911-1920", "1921-1925", "1926-1930", "1931-1935"): print(f"   camada {k}: {c46.establecimientos[k]} en 1946, {c54.establecimientos[k]} en 1954 ({c54.establecimientos[k] / c46.establecimientos[k]:.2f})")
# descomposicion de la caida del tamanio medio 1950 -> 1954
print(f"tamanio medio: 1950 {O50 / E50:.2f} | 1954 sin los fundados en 1951-54 {(O54 - o_nuevas) / (E54 - e_nuevas):.2f} | 1954 {O54 / E54:.2f}")
# (b) peso de las camadas jovenes en cada censo
B = []
for censo, t, jov, anios, med, anios2 in ((1935, c35, ["1931-1935"], 5, ["1926-1930", "1931-1935"], 10), (1946, c46, ["1942-1946"], 5, ["1936-1941", "1942-1946"], 11), (1954, c54, ["1951-1953", "1954"], 3.58, ["1946-1950", "1951-1953", "1954"], 8.58)):
    B.append(dict(censo=censo, anios_camada_joven=anios, est_joven_pct=100 * t.loc[jov, "establecimientos"].sum() / t.establecimientos.sum(), obr_joven_pct=100 * t.loc[jov, "obreros"].sum() / t.obreros.sum(), obr_por_est_joven=t.loc[jov, "obreros"].sum() / t.loc[jov, "establecimientos"].sum(),
                  anios_dos_camadas=anios2, est_dos_pct=100 * t.loc[med, "establecimientos"].sum() / t.establecimientos.sum(), obr_dos_pct=100 * t.loc[med, "obreros"].sum() / t.obreros.sum()))
B = pd.DataFrame(B); B["est_joven_pct_por_anio"] = B.est_joven_pct / B.anios_camada_joven; B["obr_joven_pct_por_anio"] = B.obr_joven_pct / B.anios_camada_joven; print(B.round(2).T.to_string()); B.to_csv(os.path.join(out, "cobertura_peso_de_las_camadas_jovenes.csv"), index=False)
