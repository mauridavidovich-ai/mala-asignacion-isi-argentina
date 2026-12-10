# 36. Modelo de tamanio de establecimiento con prima salarial por tamanio y freno al crecimiento (figura 3 y tabla A22).
#  - Parametro de escala tomado de Guner, Ventura y Xu (2008), que calibran con Estados Unidos rendimientos a escala g = 0,802 y un peso del capital v = 0,406.
#    El modelo no tiene capital: con capital alquilado y ajustable eso equivale a gamma = g (1 - v) / (1 - g v) = 0,706.
#    Sensibilidad con 0,80 (Garicano, Lelarge y Van Reenen, 2016). La grilla completa, con el 2/3 inicial y 0,85, esta en el script 39.
#  - Tope parcial: una proporcion phi de los establecimientos que no son "establecidos grandes" no puede pasar de 50 personas; el resto crece libre.
#    Establecidos grandes: los que superan las 500 personas en la economia calibrada con Estados Unidos.
#  - Para cada censo se buscan la prima salarial (omega) y la proporcion racionada (phi) que reproducen el reparto del empleo por estrato.
#    El censo de 1985 solo publica cinco clases de tamanio, asi que para 1984 los cortes son 50 y 100; la fila "1973 con los cortes de 1984" repite 1973 con esos cortes.
#    Despues se compara lo que el modelo implica con datos que no se usaron: la prima salarial medida, el tamanio medio y el producto por ocupado relativo.
# Uso: python 36_modelo_prima_salarial_y_freno_por_censo.py carpeta_de_salida
import sys, os, numpy as np, pandas as pd
from scipy.optimize import minimize
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40)
N = 2500; UMB = 11.0; TOPE = 50.0

def resolver(omega, gamma, k, zmax, phi=0.0, z_est=None):
    z1 = np.exp(np.linspace(0, np.log(zmax), N)); m1 = k * z1 ** (-k - 1) * np.gradient(z1); m1 = m1 / m1.sum()
    z = np.concatenate([z1, z1]); m = np.concatenate([m1 * (1 - phi), m1 * phi]); frenado = np.concatenate([np.zeros(N, bool), (z1 < z_est) if z_est else np.zeros(N, bool)]); lz = np.log(z)
    def firmas(w0):
        Lb = np.maximum(z * (gamma / w0) ** (1 / (1 - gamma)), 1.0)
        x = np.maximum((np.log(gamma) + (1 - gamma) * lz + omega * np.log(UMB) - np.log(w0 * (1 + omega))) / (1 - gamma + omega), 0.0)
        for _ in range(7):
            g = np.log(gamma) + (1 - gamma) * lz + (gamma - 1) * x - np.log(w0) - omega * (x - np.log(UMB)) - np.log1p(omega * (1 - np.exp(-x)))
            dg = (gamma - 1) - omega - omega * np.exp(-x) / (1 + omega * (1 - np.exp(-x))); x = np.maximum(x - g / dg, 0.0)
        La = np.exp(x); L = np.where(Lb <= UMB, Lb, np.where(La >= UMB, La, UMB)); L = np.where(frenado & (L > TOPE), TOPE, L)
        sal = w0 * np.where(L > UMB, (L / UMB) ** omega, 1.0); y = z ** (1 - gamma) * L ** gamma
        return L, sal, y, (y - sal * (L - 1)) >= w0
    def exceso(w0):
        L, sal, y, emp = firmas(w0); return (m * (L - 1) * emp).sum() - (m * ~emp).sum()
    a, b = 1e-2, 1e2
    for _ in range(45):
        c = np.sqrt(a * b)
        if exceso(c) > 0: a = c
        else: b = c
    w0 = np.sqrt(a * b); L, sal, y, emp = firmas(w0)
    return dict(w0=w0, z=z[emp], m=m[emp], L=L[emp], sal=sal[emp], y=y[emp], Y=(m * y * emp).sum())

def partes(r, cortes, base):       # base "obreros": asalariados, establecimientos con al menos uno; base "personal": todas las personas
    if base == "obreros": v = r["L"] - 1; s = v >= 1; e = (r["m"] * v)[s]; v = v[s]
    else: v = r["L"]; e = r["m"] * v
    return np.array([100 * e[(v > a) & (v <= b)].sum() / e.sum() for a, b in cortes])
def otros(r):
    L = r["L"]; e = r["m"] * L; va = r["m"] * r["y"]; t = e.sum()
    rel = lambda a, b: (va[(L > a) & (L <= b)].sum() / e[(L > a) & (L <= b)].sum()) / (va.sum() / t)
    g = L >= 11; x = np.log(L[g]); wt = e[g]
    def pend(q):
        q = np.log(q[g]); mx = np.average(x, weights=wt); mq = np.average(q, weights=wt); return (wt * (x - mx) * (q - mq)).sum() / (wt * (x - mx) ** 2).sum()
    return dict(ocupados_por_establecimiento=t / r["m"].sum(), va_rel_hasta_5=rel(0, 5.5), va_rel_mas_de_100=rel(100.5, 1e12), pendiente_va=pend(r["y"] / L), hasta_10=100 * e[L <= 10.5].sum() / t)

US = np.array([2.8, 14.9, 43.3, 41.8, 57.7])
def calibrar(gamma):
    def perd(p):
        k, lz = p
        if not (0.2 < k < 3 and 4 < lz < 40): return 1e6
        r = resolver(0.058, gamma, k, np.exp(lz)); l = r["L"] - 1; s = l >= 1; e = (r["m"] * l)[s]; l = l[s]; t = e.sum()
        mo = np.array([100 * e[l < 9.5].sum() / t, 100 * e[l <= 50].sum() / t, 100 * e[(l > 50) & (l <= 500)].sum() / t, 100 * e[l > 500].sum() / t, t / r["m"][s].sum()])
        return ((mo[:4] - US[:4]) ** 2).sum() + (30 * np.log(mo[4] / US[4])) ** 2
    s = min((minimize(perd, x0, method="Nelder-Mead", options=dict(xatol=2e-3, fatol=5e-3, maxiter=160)) for x0 in ([0.4, 17], [0.36, 20])), key=lambda q: q.fun)
    return s.x[0], np.exp(s.x[1]), s.fun

# reparto del empleo por estrato en cada censo (porcentajes) y datos que no se usan para ajustar
E3 = [(0, 50.5), (50.5, 500.5), (500.5, 1e12)]
CENSOS = [("1935", "obreros", E3, [41.0, 37.7, 21.3], dict(tam=12.3, prima="0,04 entre ramas")),
          ("1946", "obreros", E3, [41.1, 36.2, 22.7], dict(tam=13.8, prima="0,06 entre ramas")),
          ("1954", "obreros", E3, [42.0, 32.6, 25.4], dict(tam=9.4, prima="")),
          ("1963", "personal", E3, [49.7, 30.0, 20.3], dict(tam=10.2, va5=0.48, va100=1.34, prima="")),
          ("1973", "personal", E3, [41.3, 33.8, 24.9], dict(tam=12.1, va5=0.35, va100=1.39, prima="0,16 dentro de la rama")),
          ("1984", "personal", [(0, 50.5), (50.5, 100.5), (100.5, 1e12)], [45.7, 10.7, 43.7], dict(tam=12.6, va5=0.26, va100=1.61, prima="0,23 dentro de la division")),
          ("1973 con los cortes de 1984", "personal", [(0, 50.5), (50.5, 100.5), (100.5, 1e12)], [41.3, 9.4, 49.4], dict(tam=12.1, va5=0.35, va100=1.39, prima="0,16 dentro de la rama")),
          ("Estados Unidos 1972", "obreros", E3, [14.9, 43.3, 41.8], dict(tam=57.7, prima="0,058 dentro de la industria"))]
def principal(out):
    os.makedirs(out, exist_ok=True)
    filas = []; cal = []
    for gamma, nom in ((0.802 * (1 - 0.406) / (1 - 0.802 * 0.406), "escala 0,71"), (0.80, "escala 0,80")):
        k, zmax, f = calibrar(gamma); base0 = resolver(0.0, gamma, k, zmax); rus = resolver(0.058, gamma, k, zmax); z_est = rus["z"][rus["L"] > 500].min()
        print(f"\n=== {nom}: k = {k:.3f}, log zmax = {np.log(zmax):.1f}, perdida de la calibracion = {f:.2f}")
        l_ = rus["L"] - 1; s_ = l_ >= 1; e_ = (rus["m"] * l_)[s_]; l_ = l_[s_]; t_ = e_.sum()
        cal.append(dict(calibracion=nom, gamma=gamma, k=k, log_zmax=np.log(zmax), hasta_9=100 * e_[l_ < 9.5].sum() / t_, hasta_50=100 * e_[l_ <= 50].sum() / t_, de_51_a_500=100 * e_[(l_ > 50) & (l_ <= 500)].sum() / t_,
                        mas_de_500=100 * e_[l_ > 500].sum() / t_, empleados_por_establecimiento=t_ / rus["m"][s_].sum()))
        for censo, bas, cortes, obj, ex in CENSOS:
            obj = np.array(obj)
            def perd(p):
                om, ph = p
                if not (0.0 <= om <= 0.6 and 0.0 <= ph <= 0.98): return 1e6
                return ((partes(resolver(om, gamma, k, zmax, ph, z_est), cortes, bas) - obj) ** 2).sum()
            s = minimize(perd, [0.12, 0.3], method="Nelder-Mead", options=dict(xatol=3e-3, fatol=2e-2, maxiter=110))
            if s.fun > 4: s = min(s, minimize(perd, [0.25, 0.7], method="Nelder-Mead", options=dict(xatol=3e-3, fatol=2e-2, maxiter=110)), key=lambda q: q.fun)
            print(censo, "listo", flush=True)
            om, ph = s.x; r = resolver(om, gamma, k, zmax, ph, z_est); mo = partes(r, cortes, bas); o = otros(r)
            solo = resolver(om, gamma, k, zmax)          # misma prima, sin tope: para repartir la perdida de producto
            filas.append(dict(calibracion=nom, censo=censo, prima_implicita=om, proporcion_frenada=ph, error_del_ajuste=np.sqrt(s.fun), modelo_estratos=" / ".join(f"{q:.0f}" for q in mo), dato_estratos=" / ".join(f"{q:.0f}" for q in obj),
                              prima_medida=ex.get("prima", ""), tam_modelo=o["ocupados_por_establecimiento"], tam_dato=ex.get("tam"), va5_modelo=o["va_rel_hasta_5"], va5_dato=ex.get("va5"), va100_modelo=o["va_rel_mas_de_100"], va100_dato=ex.get("va100"),
                              pendiente_va_modelo=o["pendiente_va"], hasta_10_modelo=o["hasta_10"], perdida_total_pct=100 * (1 - r["Y"] / rus["Y"]), perdida_solo_prima_pct=100 * (1 - solo["Y"] / rus["Y"])))
            print(censo, {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in filas[-1].items() if kk not in ("calibracion", "censo")})
    R = pd.DataFrame(filas); R.round(4).to_csv(f"{out}/modelo_prima_y_freno_implicitos_por_censo.csv", index=False)
    pd.DataFrame(cal).round(4).to_csv(f"{out}/modelo_calibracion_con_estados_unidos.csv", index=False); print(pd.DataFrame(cal).round(3).to_string(index=False))

if __name__ == "__main__":
    principal(sys.argv[1])
