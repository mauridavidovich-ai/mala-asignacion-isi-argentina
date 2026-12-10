# 39. El parametro de escala del modelo (script 36): que valor piden los salarios y que valores da la literatura.
#  El reparto del empleo por tamanio identifica, en lo esencial, el cociente entre la prima salarial y (1 - gamma). Por eso la prima que el modelo
#  deduce depende del gamma elegido. Este script:
#   1. repite el ejercicio por censo para una grilla de gamma;
#   2. busca, por interpolacion, el gamma con el que la prima implicita iguala a la medida con salarios (0,16 en 1973 y 0,23 en 1984);
#      si el modelo es coherente, ese gamma tiene que ser el mismo en los dos censos;
#   3. lo compara con anclas externas. El modelo no tiene capital; si el capital se alquila y se ajusta, una funcion z^(1-g) (k^v n^(1-v))^g
#      equivale exactamente a una funcion solo con trabajo con gamma = g (1 - v) / (1 - g v).
#      Guner, Ventura y Xu (2008): g = 0,802 y v = 0,406, calibrados con el censo economico de Estados Unidos -> gamma = 0,706.
#      Atkeson y Kehoe (2005): g = 0,85; con v = 1/3 -> gamma = 0,791.  Garicano, Lelarge y Van Reenen (2016), modelo solo con trabajo: 0,80.
#      Hsieh y Klenow (2009), con los parametros de la seccion 4 del paper (sigma = 3, participacion del trabajo 0,7): capital fijo 0,467; capital ajustable 0,583.
# Uso: python 39_parametro_de_escala_ancla_externa.py carpeta_de_salida
import sys, os, importlib.util, numpy as np, pandas as pd
from scipy.optimize import minimize
aqui = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("modelo", os.path.join(aqui, "36_modelo_prima_salarial_y_freno_por_censo.py")); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
out = sys.argv[1]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
red = lambda g, v: g * (1 - v) / (1 - g * v)
ANCLAS = [("Hsieh y Klenow (2009), capital fijo", 0.7 * 2 / 3), ("Hsieh y Klenow (2009), capital ajustable", (0.7 * 2 / 3) / (1 - 0.3 * 2 / 3)), ("valor inicial del trabajo: (sigma - 1) / sigma", 2 / 3),
          ("Guner, Ventura y Xu (2008), capital ajustable: valor del paper", red(0.802, 0.406)), ("Atkeson y Kehoe (2005), capital ajustable", red(0.85, 1 / 3)), ("Garicano, Lelarge y Van Reenen (2016)", 0.80), ("Atkeson y Kehoe (2005), sin ajustar", 0.85)]
GRILLA = sorted(set([0.75] + [g for _, g in ANCLAS]))
MEDIDA = {"1973": 0.16, "1973 con los cortes de 1984": 0.16, "1984": 0.23}
filas = []
for gamma in GRILLA:
    k, zmax, f = M.calibrar(gamma); rus = M.resolver(0.058, gamma, k, zmax); z_est = rus["z"][rus["L"] > 500].min()
    for censo, bas, cortes, obj, ex in M.CENSOS:
        if censo.startswith("Estados"): continue
        obj = np.array(obj)
        def perd(p):
            om, ph = p
            if not (0.0 <= om <= 0.8 and 0.0 <= ph <= 0.98): return 1e6
            return ((M.partes(M.resolver(om, gamma, k, zmax, ph, z_est), cortes, bas) - obj) ** 2).sum()
        s = minimize(perd, [0.12, 0.3], method="Nelder-Mead", options=dict(xatol=3e-3, fatol=2e-2, maxiter=110))      # la misma busqueda que el script 36
        if s.fun > 4: s = min(s, minimize(perd, [0.25, 0.7], method="Nelder-Mead", options=dict(xatol=3e-3, fatol=2e-2, maxiter=110)), key=lambda q: q.fun)
        om, ph = s.x; r = M.resolver(om, gamma, k, zmax, ph, z_est); o = M.otros(r); solo = M.resolver(om, gamma, k, zmax)
        filas.append(dict(gamma=gamma, perdida_calibracion=f, censo=censo, prima_implicita=om, proporcion_frenada=ph, error_del_ajuste=np.sqrt(s.fun), prima_sobre_uno_menos_gamma=om / (1 - gamma), pendiente_va=o["pendiente_va"],
                          va5=o["va_rel_hasta_5"], va100=o["va_rel_mas_de_100"], tam=o["ocupados_por_establecimiento"], hasta_10=o["hasta_10"], perdida_total_pct=100 * (1 - r["Y"] / rus["Y"]), perdida_solo_prima_pct=100 * (1 - solo["Y"] / rus["Y"])))
    print("gamma", gamma, "listo", flush=True)
R = pd.DataFrame(filas); R.round(4).to_csv(f"{out}/prima_y_freno_por_gamma.csv", index=False)
print(R.pivot(index="gamma", columns="censo", values="prima_implicita").round(3).to_string()); print(R.pivot(index="gamma", columns="censo", values="proporcion_frenada").round(3).to_string())
inv = []
for censo, med in MEDIDA.items():
    d = R[R.censo == censo].sort_values("prima_implicita"); inv.append(dict(censo=censo, prima_medida=med, gamma_que_iguala=float(np.interp(med, d.prima_implicita.values, d.gamma.values))))
I = pd.DataFrame(inv); I.round(4).to_csv(f"{out}/gamma_que_iguala_la_prima_medida.csv", index=False); print(I.round(3).to_string(index=False))
A = pd.DataFrame([dict(ancla=n, gamma=g, **{f"prima_{c}": float(np.interp(g, R[R.censo == c].gamma.values, R[R.censo == c].prima_implicita.values)) for c in MEDIDA}) for n, g in ANCLAS])
A.round(4).to_csv(f"{out}/prima_implicita_segun_ancla.csv", index=False); print(A.round(3).to_string(index=False))
