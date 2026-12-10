# 35. El lado del capital entre industrias, 1973: una medida aproximada con la fuerza motriz y la energia, contra Estados Unidos.
# El censo de 1974 no trae el capital. Trae la fuerza motriz instalada (HP) y el gasto en combustibles y energia electrica.
# Se agregan las ramas a 28 industrias (CIIU Rev. 2, tres digitos; 311 y 312 juntas; sin tabaco ni refinacion de petroleo) y se compara,
# industria por industria, con Estados Unidos en 1973 (NBER-CES: equipo, energia, empleo, nomina, valor agregado), llevado a la misma clasificacion
# con una correspondencia propia desde la SIC de 1987. Como las unidades difieren (HP contra dolares de equipo), todo se compara en desvios
# respecto del promedio ponderado: lo que se mide es si el reparto del capital entre industrias se parece al de Estados Unidos.
# Uso: python 35_capital_entre_ramas_1973_y_eeuu.py cne1974_cuadro1l_escalas_controladas.csv nberces_s1987.csv balassa1982_tabla5_9.csv \
#        cepal1959_matriz_1950_sectores_industriales.csv cne1985_cuadro6_division_tamanio.csv carpeta_de_salida
import sys, os, numpy as np, pandas as pd
f74, fus, fbal, fmat, f85, out = sys.argv[1:7]; os.makedirs(out, exist_ok=True); pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40)
NOM = {311: "Alimentos", 313: "Bebidas", 321: "Textiles", 322: "Confecciones", 323: "Cuero", 324: "Calzado", 331: "Madera", 332: "Muebles", 341: "Papel", 342: "Imprenta",
       351: "Quimicos industriales", 352: "Otros quimicos", 354: "Derivados del petroleo y carbon", 355: "Caucho", 356: "Plasticos", 361: "Loza y porcelana", 362: "Vidrio",
       369: "Otros minerales no metalicos", 371: "Hierro y acero", 372: "Metales no ferrosos", 381: "Productos metalicos", 382: "Maquinaria no electrica",
       383: "Maquinaria electrica", 384: "Material de transporte", 385: "Instrumentos", 390: "Otras industrias"}
def isic_de_sic(s4):          # SIC de 1987 (cuatro digitos) -> CIIU Rev. 2 (tres digitos); correspondencia propia y aproximada
    s3, s2 = s4 // 10, s4 // 100
    if s3 == 208: return 313
    if s2 == 20: return 311
    if s2 == 21: return 314
    if s2 == 22: return 321
    if s2 == 23: return 322
    if s3 in (313, 314): return 324
    if s2 == 31: return 323
    if s2 in (24, 25, 26, 27): return {24: 331, 25: 332, 26: 341, 27: 342}[s2]
    if s3 in (281, 282, 286, 287): return 351
    if s2 == 28: return 352
    if s3 == 291: return 353
    if s2 == 29: return 354
    if s3 == 308: return 356
    if s2 == 30: return 355
    if s3 == 326: return 361
    if s3 in (321, 322, 323): return 362
    if s2 == 32: return 369
    if s3 in (331, 332, 339): return 371
    if s2 == 33: return 372
    return {34: 381, 35: 382, 36: 383, 37: 384, 38: 385, 39: 390}[s2]

# ---- Argentina, 1973: filas controladas del cuadro por rama y escala
e = pd.read_csv(f74); v = e[e.verificada & (e.valor_agregado > 0) & (e.personal_total > 0)].copy()
v["energia"] = v.combustibles.fillna(0) + v.energia_electrica.fillna(0); v["i3"] = (v.rama_ciiu_rev2 // 100).replace({312: 311}); v["r4"] = v.rama_ciiu_rev2 // 10
v = v[v.fuerza_motriz_hp.notna() & v.remuneracion_total.notna()]
A = v.groupby("i3").agg(hp=("fuerza_motriz_hp", "sum"), L=("personal_total", "sum"), w=("remuneracion_total", "sum"), va=("valor_agregado", "sum"), en=("energia", "sum"), vp=("produccion", "sum"))
print("Argentina, filas usadas:", len(v), "| personal:", int(v.personal_total.sum()), "| industrias:", len(A))
# ---- Estados Unidos, 1973
u = pd.read_csv(fus); u = u[u.year == 1973].copy(); u["i3"] = u.sic.map(isic_de_sic)
U = u.groupby("i3").agg(us_equip=("equip", "sum"), us_cap=("cap", "sum"), us_L=("emp", "sum"), us_w=("pay", "sum"), us_va=("vadd", "sum"), us_en=("energy", "sum"))
T = A.join(U, how="inner").drop(index=[314, 353], errors="ignore"); T["nombre"] = [NOM.get(i, str(i)) for i in T.index]
# proteccion nominal de 1969 (Balassa, tabla 5.9) con la correspondencia del script de la brecha por rama; insumos importados de 1950 por sector de la matriz
C4 = {3111:[201],3112:[202],3113:[203],3114:[204],3115:[312],3116:[205],3117:[206],3118:[207],3119:[208],3121:[209],3122:[209],3131:[211],3132:[212],3133:[213],3134:[214],3140:[220],
      3211:[231],3212:[244],3213:[232],3214:[239],3215:[233],3219:[239],3220:[243],3231:[291],3232:[292],3233:[293],3240:[241],3311:[251],3312:[252],3319:[259],3320:[260],3411:[271],3412:[272],
      3419:[279],3420:[280],3511:[311],3512:[311],3513:[311],3521:[313],3522:[319],3523:[319],3529:[319],3530:[321],3540:[329],3551:[300],3559:[309],3560:[399],3610:[333],3620:[332],3691:[331],
      3692:[334],3699:[339],3710:[341],3720:[342],3811:[350],3812:[350],3813:[350],3819:[350],3821:[360],3822:[360],3823:[360],3824:[360],3825:[369],3829:[360],3831:[370],3832:[370,379],
      3833:[379],3839:[379],3841:[381],3842:[382],3843:[383],3844:[385],3845:[386],3849:[389],3851:[391],3852:[392],3853:[393],3901:[394],3902:[395],3903:[399],3909:[399]}
t59 = pd.read_csv(fbal).set_index("sector_ciiu_rev1").tipo_cambio_mercancia_mercado_interno
v["prot"] = [np.mean([t59[s] for s in C4[k]]) - 1 if k in C4 else np.nan for k in v.r4]
T["proteccion_1969"] = v[v.prot.notna()].groupby("i3").apply(lambda g: np.average(g.prot, weights=g.personal_total))
def sector(t):
    return ("alimentos" if t in (311, 313) else "textiles" if t == 321 else "confecciones" if t == 322 else "cuero" if t in (323, 324) else "madera" if t in (331, 332) else
            "papel" if t in (341, 342) else "quimicos" if t in (351, 352) else "combustibles" if t == 354 else "caucho" if t == 355 else "piedras" if t in (361, 362, 369) else
            "metales" if t in (371, 372, 381) else "vehiculos_maq" if t in (382, 384) else "maq_electrica" if t == 383 else "otras")
m = pd.read_csv(fmat).set_index("sector"); T["insumo_importado_1950"] = [m.coef_insumo_importado[sector(i)] for i in T.index]

pes = T.L / T.L.sum()
def dm(x): x = np.log(x); return x - (pes * x).sum()
def de(x): return float(np.sqrt((pes * (x - (pes * x).sum()) ** 2).sum()))
def cp(x, y): return float((pes * (x - (pes * x).sum()) * (y - (pes * y).sum())).sum() / (de(x) * de(y)))
def rk(z): return pd.Series(np.asarray(z, float)).rank().values
def sp(x, y, n=200000):
    ok = ~(np.isnan(np.asarray(x, float)) | np.isnan(np.asarray(y, float))); rx, ry = rk(np.asarray(x)[ok]), rk(np.asarray(y)[ok]); r0 = np.corrcoef(rx, ry)[0, 1]; rng = np.random.default_rng(20261205)
    P = np.array([rng.permutation(rx) for _ in range(n)]); P = P - P.mean(1, keepdims=True); yc = ry - ry.mean()
    return float(r0), float(np.mean(np.abs(P @ yc / np.sqrt((P ** 2).sum(1) * (yc ** 2).sum())) >= abs(r0) - 1e-12)), int(ok.sum())
T["l_hp_L"], T["l_us_equip_L"] = dm(T.hp / T.L), dm(T.us_equip / T.us_L); T["l_en_L"], T["l_us_en_L"] = dm(T.en / T.L), dm(T.us_en / T.us_L); T["l_va_L"], T["l_us_va_L"] = dm(T.va / T.L), dm(T.us_va / T.us_L)
T["desvio_producto_por_ocupado"] = T.l_va_L - T.l_us_va_L                                   # lado del trabajo
T["desvio_producto_por_capital_hp"] = dm(T.va / T.hp) - dm(T.us_va / T.us_equip)             # lado del capital, con fuerza motriz
T["desvio_producto_por_energia"] = dm(T.va / T.en) - dm(T.us_va / T.us_en)                   # lado del capital, con energia (mismo concepto en los dos paises)
T["desvio_capital_por_salario_hp"] = dm(T.hp / T.w) - dm(T.us_equip / T.us_w)                # capital por peso de salario, contra el patron de Estados Unidos
T["desvio_energia_por_salario"] = dm(T.en / T.w) - dm(T.us_en / T.us_w)
print(T[["nombre", "L", "proteccion_1969", "insumo_importado_1950", "desvio_producto_por_ocupado", "desvio_producto_por_capital_hp", "desvio_producto_por_energia", "desvio_capital_por_salario_hp", "desvio_energia_por_salario"]].round(2).to_string())
R = []
for a, b, n in (("l_hp_L", "l_us_equip_L", "fuerza motriz por ocupado (ARG) y equipo por empleado (EEUU)"), ("l_en_L", "l_us_en_L", "energia por ocupado, los dos paises"), ("l_va_L", "l_us_va_L", "valor agregado por ocupado, los dos paises")):
    r0, p0, n0 = sp(T[a], T[b]); pend = float((pes * T[a] * T[b]).sum() / (pes * T[b] ** 2).sum()); R.append(dict(comparacion=n, correlacion_ponderada=cp(T[a], T[b]), correlacion_de_rangos=r0, p=p0, pendiente=pend, industrias=n0))
R = pd.DataFrame(R); print("\nSe parece el patron entre industrias al de Estados Unidos?"); print(R.round(3).to_string(index=False))
D = pd.DataFrame([dict(medida=c, desvio_estandar_ponderado=de(T[c])) for c in ("desvio_producto_por_ocupado", "desvio_producto_por_capital_hp", "desvio_producto_por_energia", "desvio_capital_por_salario_hp", "desvio_energia_por_salario")])
D.loc[len(D)] = dict(medida="correlacion entre el desvio con fuerza motriz y el desvio con energia (producto por capital)", desvio_estandar_ponderado=cp(T.desvio_producto_por_capital_hp, T.desvio_producto_por_energia))
print("\nDispersion entre industrias de los desvios respecto del patron de Estados Unidos (logaritmos)"); print(D.round(3).to_string(index=False))
C = []
for y in ("desvio_capital_por_salario_hp", "desvio_energia_por_salario", "desvio_producto_por_capital_hp", "desvio_producto_por_ocupado"):
    for x in ("proteccion_1969", "insumo_importado_1950"):
        r0, p0, n0 = sp(T[x], T[y]); C.append(dict(variable=y, contra=x, correlacion_de_rangos=r0, p=p0, industrias=n0))
C = pd.DataFrame(C); print("\nLos desvios y la politica"); print(C.round(3).to_string(index=False))

# ---- orden de magnitud: ganancia de reasignar un factor entre industrias con el otro fijo (demanda y tecnologia Cobb-Douglas, participaciones de Estados Unidos)
beta = np.minimum(1.5 * T.us_w / T.us_va, 0.95); alfa = 1 - beta
def gan(sh_va, expo, sh_factor):
    opt = sh_va * expo / (sh_va * expo).sum(); return float(np.exp((sh_va * expo * np.log(opt / sh_factor)).sum()) - 1)
wA, wU = T.va / T.va.sum(), T.us_va / T.us_va.sum(); k_en = T.en * T.us_equip / T.us_en
G = pd.DataFrame([dict(pais="Argentina", factor="trabajo (ocupados)", ganancia_pct=100 * gan(wA, beta, T.L / T.L.sum())),
                  dict(pais="Argentina", factor="capital medido por la fuerza motriz", ganancia_pct=100 * gan(wA, alfa, T.hp / T.hp.sum())),
                  dict(pais="Argentina", factor="capital implicito en la energia (energia por equipo de EEUU)", ganancia_pct=100 * gan(wA, alfa, k_en / k_en.sum())),
                  dict(pais="Estados Unidos", factor="trabajo (empleados)", ganancia_pct=100 * gan(wU, beta, T.us_L / T.us_L.sum())),
                  dict(pais="Estados Unidos", factor="capital (equipo)", ganancia_pct=100 * gan(wU, alfa, T.us_equip / T.us_equip.sum())),
                  dict(pais="Estados Unidos", factor="capital (equipo y edificios)", ganancia_pct=100 * gan(wU, alfa, T.us_cap / T.us_cap.sum()))])
print("\nGanancia de reasignar un factor entre las industrias, con el otro fijo (%)"); print(G.round(1).to_string(index=False))

# ---- 1984, nueve divisiones, cobertura completa: fuerza motriz por ocupado y producto por HP contra Estados Unidos
b = pd.read_csv(f85); b = b[b.escala == 0].set_index("division"); u84 = pd.read_csv(fus); u84 = u84[u84.year == 1984].copy(); u84["i3"] = u84.sic.map(isic_de_sic); u84["d"] = u84.i3 // 10
U84 = u84.groupby("d").agg(us_equip=("equip", "sum"), us_L=("emp", "sum"), us_va=("vadd", "sum")); B = b.join(U84, how="inner"); p84 = B.personal_total / B.personal_total.sum()
def dm84(x): x = np.log(x); return x - (p84 * x).sum()
B["l_hp_L"], B["l_us"] = dm84(B.fuerza_motriz_hp / B.personal_total), dm84(B.us_equip / B.us_L); B["desvio_va_hp"] = dm84(B.valor_agregado_censal / B.fuerza_motriz_hp) - dm84(B.us_va / B.us_equip)
B["desvio_va_L"] = dm84(B.valor_agregado_censal / B.personal_total) - dm84(B.us_va / B.us_L)
sd = lambda x: float(np.sqrt((p84 * (x - (p84 * x).sum()) ** 2).sum()))
print("\n1984, 9 divisiones: correlacion de rangos de la fuerza motriz por ocupado con el equipo por empleado de EEUU:", round(float(np.corrcoef(rk(B.l_hp_L), rk(B.l_us))[0, 1]), 2),
      "| dispersion del desvio de producto por HP:", round(sd(B.desvio_va_hp), 2), "| del desvio de producto por ocupado:", round(sd(B.desvio_va_L), 2))
T.round(4).to_csv(f"{out}/capital_por_industria_1973_argentina_y_eeuu.csv"); R.round(4).to_csv(f"{out}/capital_patron_entre_industrias.csv", index=False); D.round(4).to_csv(f"{out}/capital_dispersion_de_los_desvios.csv", index=False)
C.round(4).to_csv(f"{out}/capital_desvios_y_politica.csv", index=False); G.round(2).to_csv(f"{out}/capital_ganancia_orden_de_magnitud.csv", index=False); B[["l_hp_L", "l_us", "desvio_va_hp", "desvio_va_L"]].round(4).to_csv(f"{out}/capital_1984_por_division.csv")
