# Censo 1963/64, cuadro 3. Paso 4: correcciones (ov63.json), arreglo automatico de un digito cuando la suma lo determina,
# y lista de columnas que todavia no cierran. Salida: sol63.json {jur:{var:{fila:valor}}} y pend63.json
import json, os, sys, itertools
from t63 import JUR
D=json.load(open('tab63.json')); OV=json.load(open('ov63.json')) if os.path.exists('ov63.json') else {}
LV=['estab','personal','obreros','hp_primarios','hp_electricos']; RV=['estab63','horas','sueldos','combustibles','materias','produccion']
COD=[str(k) for k in range(20,40)]; PJ={j:p for p,j in JUR.items()}
def edits(v):
    """valores a un digito de distancia (cambio, borrado o agregado)"""
    s=str(v); out=set()
    for i in range(len(s)):
        for d in '0123456789':
            if d!=s[i] and not (i==0 and d=='0' and len(s)>1): out.add(int(s[:i]+d+s[i+1:]))
        if len(s)>1: out.add(int(s[:i]+s[i+1:]))
    for i in range(len(s)+1):
        for d in '0123456789':
            if not (i==0 and d=='0'): out.add(int(s[:i]+d+s[i:]))
    return out
SOL={}; PEND=[]; LOG=[]
for j,d in D.items():
    SOL[j]={}
    for n in LV+RV:
        c={k:v[0] for k,v in d[n].items()}; fl={k:(v[1]<0.8 or v[5]>0 or v[2]) for k,v in d[n].items()}
        for k in COD+['T']:
            key=f'{n}|{j}|{k}'
            if key in OV:
                if OV[key] is None: c.pop(k,None)
                else: c[k]=OV[key]
                fl[k]=False
        SOL[j][n]=c
    for n in LV+RV:
        c=SOL[j][n]; e=SOL[j]['estab' if n in LV else 'estab63']
        sec=[k for k in COD if e.get(k,0)>0 and k not in c]
        if 'T' not in c: PEND.append([j,n,'sin total']); continue
        df=c['T']-sum(v for k,v in c.items() if k!='T')
        if df==0 or (sec and df>0): continue
        if sec: PEND.append([j,n,f'suma supera al total en {-df} (hay celdas reservadas)']); continue
        opts=[(k,c[k]+df) for k in COD if k in c and c[k]+df in edits(c[k])]+([('T',c['T']-df)] if c['T']-df in edits(c['T']) else [])
        if len(opts)==1:
            k,v=opts[0]; LOG.append(f'{n}|{j}|{k}: {c[k]} -> {v}'); c[k]=v
        else: PEND.append([j,n,f'diferencia {df}; opciones {opts}'])
json.dump(SOL,open('sol63.json','w')); json.dump(PEND,open('pend63.json','w'))
print('arreglos automaticos:',len(LOG)); [print('  ',l) for l in LOG]
print('pendientes:',len(PEND)); [print('  ',p) for p in PEND]
