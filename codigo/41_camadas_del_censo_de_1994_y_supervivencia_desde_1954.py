# Censo Nacional Economico 1994 (datos de 1993), serie C n.o 1, industria manufacturera, cuadro 8 (p. 109): unidades censales, puestos de trabajo,
# consumo intermedio, valor agregado bruto y valor de produccion segun anio de iniciacion de actividades. Miles de pesos de 1993.
# Pregunta: los establecimientos iniciados entre 1946 y 1955 que seguian activos en 1993, ¿son mas chicos o menos productivos de lo que corresponde a su edad?
# Se compara cada camada con lo que predicen sus dos vecinas (interpolacion lineal del logaritmo en la edad), como control de cuanto se desvian las demas.
# Uso: python 41_camadas_del_censo_de_1994_y_supervivencia_desde_1954.py datos/cne1994_cuadro8_industria_por_anio_de_iniciacion.csv datos/censos_1935_1946_1954_anio_fundacion.csv carpeta_de_salida
import sys, os, numpy as np, pandas as pd
f94, f54, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 230)
T = pd.read_csv(f94); tot = T[T.camada == "Unidades productivas"].iloc[0]; D = T[T.camada != "Unidades productivas"].copy()
num = [c for c in T.columns if c != "camada"]; dif = D[num].sum() - tot[num]; print("control: suma de las camadas menos el total impreso:", dict(dif[dif != 0]) or "cero en las 13 columnas")
print("control: valor agregado = produccion - consumo intermedio:", int((D.valor_produccion - D.consumo_intermedio - D.vab).abs().max()), "| vab = sus tres componentes:", int((D.remuneracion + D.impuestos_amortizaciones_intereses + D.otros_componentes - D.vab).abs().max()), "| puestos = asalariados + no asalariados:", int((D.asalariados + D.no_asalariados - D.puestos).abs().max()))
C = D[D.camada != "Sin dato"].copy(); C["edad"] = [65.0, 52.5, 42.5, 32.5, 22.5, 12.5, 5.0, 2.5, 1.5, 0.5]      # edad media a fines de 1993; la de la primera camada es un supuesto
C["tam"] = C.puestos / C.unidades; C["no_asal_pct"] = 100 * C.no_asalariados / C.puestos; C["salario"] = C.remuneracion / C.asalariados; C["vbp_pp"] = C.valor_produccion / C.puestos; C["vab_pp"] = C.vab / C.puestos
C["vab_sin_imp_pp"] = (C.remuneracion + C.otros_componentes) / C.puestos; C["imp_sobre_vab"] = C.impuestos_amortizaciones_intereses / C.vab; C["pct_unidades"] = 100 * C.unidades / C.unidades.sum(); C["pct_puestos"] = 100 * C.puestos / C.puestos.sum()
print(C[["camada", "unidades", "puestos", "pct_unidades", "pct_puestos", "tam", "no_asal_pct", "salario", "vbp_pp", "vab_pp", "vab_sin_imp_pp", "imp_sobre_vab"]].round(2).to_string(index=False))
R = []
for k in range(1, 7):                                                        # camadas con dos vecinas, de 1936-1945 a 1986-1990
    a, b, c = C.iloc[k - 1], C.iloc[k], C.iloc[k + 1]; w = (b.edad - c.edad) / (a.edad - c.edad); f = dict(camada=b.camada)
    for v in ("tam", "salario", "vbp_pp", "vab_sin_imp_pp"): f[v + "_obs_sobre_esperado"] = b[v] / np.exp(w * np.log(a[v]) + (1 - w) * np.log(c[v]))
    R.append(f)
R = pd.DataFrame(R); print("\nObservado sobre lo que predicen las dos camadas vecinas:"); print(R.round(2).to_string(index=False)); R.to_csv(os.path.join(out, "camadas_1993_observado_sobre_vecinas.csv"), index=False); C.to_csv(os.path.join(out, "camadas_1993_por_camada.csv"), index=False)
# supervivencia 1954 -> 1993 y crecimiento de los sobrevivientes (definiciones distintas: obreros en 1954, puestos de trabajo en 1993)
F = pd.read_csv(f54); c54 = F[F.censo == 1954].set_index("anio_fundacion"); g = {"Con anterioridad a 1936": ["Hasta 1850", "1851-1870", "1871-1890", "1891-1900", "1901-1910", "1911-1920", "1921-1925", "1926-1930", "1931-1935"], "1936-1945": ["1936-1940", "1941-1945"], "1946-1955": ["1946-1950", "1951-1953", "1954"]}
S = []
for k, v in g.items():
    e, o, p = c54.loc[v, "establecimientos"].sum(), c54.loc[v, "obreros"].sum(), c54.loc[v, "obreros"].sum() + c54.loc[v, "empleados"].sum(); r = C[C.camada == k].iloc[0]
    S.append(dict(camada=k, est_1954=e, personal_por_est_1954=p / e, unidades_1993=r.unidades, quedan_pct=100 * r.unidades / e, puestos_por_unidad_1993=r.tam, veces=r.tam / (p / e)))
S = pd.DataFrame(S); print("\nDel censo de 1954 al de 1994 (la camada 1946-1955 de 1954 llega solo hasta julio de 1954):"); print(S.round(2).to_string(index=False)); S.to_csv(os.path.join(out, "camadas_1954_a_1993_supervivencia.csv"), index=False)

# Proporcion equivalente entre los censos de 1946 y 1954 (7,58 anios): fundados hasta 1945 presentes en 1954 sobre el total del censo de 1946,
# con y sin los establecimientos de 1954 sin anio de fundacion. Es una cota superior, porque el censo de 1954 tiene mas cobertura.
c46 = F[F.censo == 1946].set_index("anio_fundacion"); E46 = c46.establecimientos.sum()
viejas = ["Hasta 1850", "1851-1870", "1871-1890", "1891-1900", "1901-1910", "1911-1920", "1921-1925", "1926-1930", "1931-1935", "1936-1940", "1941-1945"]
P = []
for nom, n in (("solo con fecha", c54.loc[viejas, "establecimientos"].sum()), ("mas todos los sin fecha", c54.loc[viejas, "establecimientos"].sum() + c54.loc["Indeterminado", "establecimientos"])):
    P.append(dict(supuesto=nom, presentes_en_1954=n, total_1946=E46, proporcion=n / E46, salida_anual=1 - (n / E46) ** (1 / 7.58)))
tot54 = S.est_1954.sum(); tot93 = S.unidades_1993.sum()
P.append(dict(supuesto="1954 a 1993, iniciados hasta 1955", presentes_en_1954=tot93, total_1946=tot54, proporcion=tot93 / tot54, salida_anual=1 - (tot93 / tot54) ** (1 / 39.4)))
P = pd.DataFrame(P); print("\nProporcion que perdura y salida anual implicita (en la ultima fila: unidades de 1993 sobre establecimientos de 1954):"); print(P.round(4).to_string(index=False))
P.to_csv(os.path.join(out, "proporcion_que_perdura_1946_1954_y_1954_1993.csv"), index=False)
