# Censo 1963/64, resultados generales, cuadro 3. Paso 5: exporta datos/cne1963_jurisdiccion_agrupacion.csv y repite los controles.
import json, csv, os
S=json.load(open('sol63.json')); OV=json.load(open('ov63.json'))
LV=['estab','personal','obreros','hp_primarios','hp_electricos']; RV=['estab63','horas','sueldos','combustibles','materias','produccion']
NOM={'estab':'establecimientos_1964','personal':'personal_1964','obreros':'obreros_1964','hp_primarios':'hp_motores_primarios','hp_electricos':'hp_motores_electricos',
     'estab63':'establecimientos_1963','horas':'horas_obrero_centenares','sueldos':'sueldos_y_salarios','combustibles':'combustibles_y_lubricantes','materias':'materia_prima','produccion':'productos_elaborados'}
ACC={'Cordoba':'Córdoba','Entre Rios':'Entre Ríos','Neuquen':'Neuquén','Rio Negro':'Río Negro','Tucuman':'Tucumán','Demas partidos de Buenos Aires':'Demás partidos de Buenos Aires','TOTAL DEL PAIS':'Total del país'}
R=[str(k) for k in range(20,40)]+['T']; rows=[]
for j,d in S.items():
    for k in R:
        r={'censo':1963,'jurisdiccion':ACC.get(j,j),'agrupacion':'total' if k=='T' else k}; res=0
        for n in LV+RV:
            e=d['estab' if n in LV else 'estab63'].get(k,0); v=d[n].get(k)
            if v is None:
                if e in (1,2): res=1; v=''
                elif e==0: v=0
                else: v=0        # blanco con 3 o mas establecimientos: la columna cierra, es un cero sin guion
            r[NOM[n]]=v
        r['dato_reservado']=res; r['corregido_a_mano']=int(any(f'{n}|{j}|{k}' in OV for n in LV+RV)); rows.append(r)
out='../clean/datos/cne1963_jurisdiccion_agrupacion.csv'
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows),'filas ->',out,'| celdas corregidas a mano:',len(OV),'| filas con dato reservado:',sum(r['dato_reservado'] for r in rows))
t=[r for r in rows if r['jurisdiccion']=='Total del país' and r['agrupacion']=='total'][0]; print({k:v for k,v in t.items() if k not in ('censo','jurisdiccion','agrupacion')})
