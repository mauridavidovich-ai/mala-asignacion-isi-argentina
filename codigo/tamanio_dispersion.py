# -*- coding: utf-8 -*-
# Distribución del tamaño de los establecimientos y su dispersión, Argentina y Estados Unidos.
# Uso: python3 tamanio_dispersion.py <carpeta con SIZ63MOD/SIZ67MOD/SIZ72MOD> <salida.json>
# Argentina: datos/cne1963_escala.csv (CNE 1963, cuadro 5, clase C, total del país),
#            datos/cne1974_cuadro3i_personal.csv (CNE 1974, cuadro 3 i),
#            datos/cne1985_division_tamanio_est_pers.csv (CNE 1985, cuadro 6).
# Dispersión = desvío del logaritmo del tamaño medio de cada clase, ponderado por
# establecimientos o por empleo. Con clases agrupadas es una aproximación.
import csv, json, math, sys
sys.path.insert(0, '.'); import us_parse as U

def sd(p):
    W = sum(w for w, _ in p); m = sum(w * x for w, x in p) / W
    return math.sqrt(sum(w * (x - m) ** 2 for w, x in p) / W)
def resumen(cl):
    E = sum(e for e, _ in cl); P = sum(p for _, p in cl)
    return dict(establecimientos=round(E), personal=round(P), tamanio_medio=round(P / E, 1),
                est_pct=[round(100 * e / E, 1) for e, _ in cl], pers_pct=[round(100 * p / P, 1) for _, p in cl],
                desvio_por_establecimientos=round(sd([(e, math.log(p / e)) for e, p in cl]), 3),
                desvio_por_empleo=round(sd([(p, math.log(p / e)) for e, p in cl]), 3))
def agrupar(fino, mapa, n):
    o = [[0, 0] for _ in range(n)]
    for k, (e, p) in fino.items(): o[mapa(k)][0] += e; o[mapa(k)][1] += p
    return o
# clases comunes: 5 = hasta 5 | 6-10 | 11-50 | 51-100 | más de 100 ; 7 = ídem, con 101-500 | 501-1000 | más de 1000
#                 4 = hasta 10 | 11-50 | 51-100 | más de 100 (la única que permiten los censos de 1935 y 1946)
def cuatro(c5): return [[c5[0][0] + c5[1][0], c5[0][1] + c5[1][1]]] + [list(x) for x in c5[2:]]
res = {}
# 1935 y 1946: clasifican por obreros y cuentan obreros; sin los establecimientos sin personal obrero
o = {}
for r in csv.DictReader(open('datos/censos1935_1946_obreros_por_escala.csv')):
    if int(r['obreros']) == 0: continue
    k = r['obreros_por_establecimiento']; n = int(k.split()[-1]) if k[0].isdigit() and k.split()[-1].isdigit() else None
    cl = 0 if k.startswith('Hasta') or k == '6 a 10' else 3 if k.startswith('Mas') or int(k.split()[0]) > 100 else 1 if n <= 50 else 2
    c = o.setdefault(int(r['censo']), [[0, 0] for _ in range(4)]); c[cl][0] += int(r['establecimientos']); c[cl][1] += int(r['obreros'])
for a in (1935, 1946): res[f'Argentina {a}'] = dict(cuatro=resumen(o[a]))
f = {int(r['codigo']): (int(r['est']), int(r['pers'])) for r in csv.DictReader(open('datos/cne1963_escala.csv'))}
m5 = lambda k: 0 if k <= 4 else 1 if k == 5 else 2 if k <= 9 else 3 if k <= 12 else 4
m7 = lambda k: m5(k) if k <= 12 else 4 if k <= 17 else 5 if k <= 20 else 6
res['Argentina 1963'] = dict(cinco=resumen(agrupar(f, m5, 5)), siete=resumen(agrupar(f, m7, 7)), cuatro=resumen(cuatro(agrupar(f, m5, 5))))
f = {}
for r in csv.DictReader(open('datos/cne1974_cuadro3i_personal.csv')):
    p = sum(int(r[x]) for x in ('propietarios', 'familiares', 'remunerados_produccion', 'remunerados_no_produccion'))
    if p > 0: f[int(r['codigo_escala'])] = (int(r['establecimientos']), p)
m5 = lambda k: 0 if k <= 3 else 1 if k == 4 else 2 if k <= 8 else 3 if k <= 10 else 4
m7 = lambda k: m5(k) if k <= 10 else 4 if k <= 13 else 5 if k == 14 else 6
res['Argentina 1973'] = dict(cinco=resumen(agrupar(f, m5, 5)), siete=resumen(agrupar(f, m7, 7)), cuatro=resumen(cuatro(agrupar(f, m5, 5))))
c = [[0, 0] for _ in range(5)]
for r in csv.DictReader(open('datos/cne1985_division_tamanio_est_pers.csv')):
    c[int(r['escala']) - 1][0] += int(r['establecimientos']); c[int(r['escala']) - 1][1] += int(r['personal_total'])
res['Argentina 1984'] = dict(cinco=resumen(c), cuatro=resumen(cuatro(c)))
d = sys.argv[1]
for a, r in ((1963, U.rows63(d + '/f2722958.txt')), (1967, U.rows72(d + '/f2722959.txt', 1, (4, 3, 2, 7, 7, 8, 7, 7, 7, 8, 8, 8, 7, 7))), (1972, U.rows72(d + '/f2722960.txt', 0))):
    k = 1 if r[0]['emp'] > 1e5 else 1000
    f = {cl: (r[cl]['est'], r[cl]['emp'] * k) for cl in range(1, 11)}
    m5 = lambda cl: 0 if cl == 1 else 1 if cl == 2 else 2 if cl <= 4 else 3 if cl == 5 else 4
    m7 = lambda cl: m5(cl) if cl <= 5 else 4 if cl <= 7 else 5 if cl == 8 else 6
    res[f'Estados Unidos {a}'] = dict(cinco=resumen(agrupar(f, m5, 5)), siete=resumen(agrupar(f, m7, 7)), cuatro=resumen(cuatro(agrupar(f, m5, 5))))
json.dump(res, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
for k, v in res.items(): print(k, {n: (x['desvio_por_establecimientos'], x['desvio_por_empleo']) for n, x in v.items()})
