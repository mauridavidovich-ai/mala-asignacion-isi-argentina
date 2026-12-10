# Controles cruzados: Buenos Aires = Gran Buenos Aires + demas partidos; total del pais por agrupacion = suma de jurisdicciones (+ reservado)
import json
S=json.load(open('sol63.json')); V=['estab','personal','obreros','hp_primarios','hp_electricos','estab63','horas','sueldos','combustibles','materias','produccion']
R=[str(k) for k in range(20,40)]+['T']; BA,G,DP='Buenos Aires','Partidos del Gran Buenos Aires','Demas partidos de Buenos Aires'
print('--- Buenos Aires = GBA + demas partidos')
for n in V:
    for k in R:
        a,b,c=S[BA][n].get(k),S[G][n].get(k),S[DP][n].get(k)
        if None in (a,b,c):
            if not (a is None and (b is None or c is None)) and not (a is not None and (b is None or c is None)): print('  falta',n,k,a,b,c)
            continue
        if a!=b+c: print(f'  {n} {k}: BA {a}  GBA {b} + demas {c} = {b+c}  dif {a-b-c}')
print('--- total del pais')
J=[j for j in S if j not in ('TOTAL DEL PAIS',G,DP)]
for n in V:
    for k in R:
        t=S['TOTAL DEL PAIS'][n].get(k); vals=[S[j][n].get(k) for j in J]; e='estab' if n in V[:5] else 'estab63'
        hid=sum(1 for j in J if S[j][n].get(k) is None and S[j][e].get(k,0)>0); sm=sum(v for v in vals if v is not None)
        if t is None: print('  sin total',n,k); continue
        if (hid==0 and sm!=t) or (hid>0 and sm>t): print(f'  {n} {k}: pais {t}  suma {sm}  dif {t-sm}  jurisdicciones con reserva {hid}')
