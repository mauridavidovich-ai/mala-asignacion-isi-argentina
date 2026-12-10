# Escribe datos/censo1954_jurisdiccion_grupo.csv a partir de la solucion (sol54.json) y controla.
import json, csv
from nat54 import G as MAN, NAT, MANUF
s=json.load(open('sol54.json')); X=s['X']; M=s['M']; ov=json.load(open('ov54.json')); log=json.load(open('fixlog54.json'))
NEED=['estab','empleados','obreros','hp_primarios','hp_elec_comprada','va']
auto={(c,j,g) for c,j,g,_,_,_ in log}; man={tuple(k.split('|')) for k in ov}
rows=[]; bad=0
for j in X['estab']:
    for g in MAN:
        v=[X[c][j][g] for c in NEED]
        if any(v):
            fl='manual' if any((c,j,g) in man for c in NEED) else ('sumas' if any((c,j,g) in auto for c in NEED) else '')
            rows.append([1954,j,g]+v+[fl])
    m=[M[c][j][0] for c in NEED]; sm=[sum(X[c][j].values()) for c in NEED]
    if m!=sm: bad+=1; print('NO SUMA',j,m,sm)
    rows.append([1954,j,'TOTAL MANUFACTURERAS']+sm+[''])
with open('censo1954_jurisdiccion_grupo.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['censo','jurisdiccion','grupo']+NEED+['correccion']); w.writerows(rows)
print('filas',len(rows),'| jurisdicciones que no suman',bad,'| manual',sum(1 for r in rows if r[-1]=='manual'),'| por sumas',sum(1 for r in rows if r[-1]=='sumas'))
for c in NEED:
    tot=sum(sum(X[c][j].values()) for j in X[c]); k={g:sum(X[c][j][g] for j in X[c])-NAT[c][MAN.index(g)] for g in MAN}
    print(f"{c:17s} suma {tot:>10d} pais {MANUF[c]:>10d} dif {tot-MANUF[c]:>6d} | grupos que cierran exacto: {sum(1 for v in k.values() if v==0)} de 16")
