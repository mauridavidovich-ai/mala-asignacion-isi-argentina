# Censo industrial de 1946: cifras por jurisdiccion y grupo de industria (cuadros 19 a 67, impares).
# Parte de final46.json (dos lecturas combinadas) y aplica las correcciones leidas en la imagen de la pagina.
import json, csv
F=json.load(open('final46.json'))
MAN=['alimentos','tabaco','textiles','confecciones','madera','papel','imprenta','quimicos','petroleo','caucho','cuero','piedras','metales','vehiculos','electrica','varios']
NEED=['estab','empleados','obreros','hp_primarios','hp_elec_comprada','va']
OV={('Buenos Aires','manufactureras'):dict(hp_primarios=216493,hp_elec_comprada=369843),
 ('San Juan','piedras'):dict(obreros=491),('San Juan','vehiculos'):dict(hp_primarios=150),('San Juan','cuero'):dict(va=266),('San Juan','manufactureras'):dict(va=50246),
 ('Santa Fe','petroleo'):dict(empleados=69),('Santa Fe','manufactureras'):dict(empleados=9582,hp_elec_comprada=95841),('Santa Fe','quimicos'):dict(obreros=4011),
 ('Santa Fe','electrica'):dict(obreros=811,hp_elec_comprada=494),('Santa Fe','varios'):dict(obreros=2597),('Santa Fe','imprenta'):dict(obreros=2208,va=13556),
 ('Santa Fe','vehiculos'):dict(hp_elec_comprada=22537),
 ('Misiones','manufactureras'):dict(estab=1130,empleados=327),('Misiones','cuero'):dict(estab=32),('Misiones','metales'):dict(estab=37),('Misiones','varios'):dict(estab=17),
 ('Formosa','alimentos'):dict(estab=51),('Formosa','confecciones'):dict(estab=17),('Formosa','cuero'):dict(estab=14),('Formosa','piedras'):dict(obreros=100),('Formosa','metales'):dict(obreros=31),
 ('Neuquen','madera'):dict(hp_primarios=1007),('Neuquen','manufactureras'):dict(hp_primarios=3796),('Neuquen','cuero'):dict(empleados=0),
 ('Rio Negro','textiles'):dict(estab=1,empleados=0,obreros=6,hp_primarios=0,hp_elec_comprada=0,va=0),('Rio Negro','madera'):dict(va=4985),
 ('San Luis','varios'):dict(estab=16),('San Luis','quimicos'):dict(empleados=0),('San Luis','manufactureras'):dict(hp_primarios=2256,va=14506),
 ('Rio Negro','manufactureras'):dict(va=26246),('Santa Cruz','manufactureras'):dict(hp_primarios=1616),
 ('Chaco','alimentos'):dict(estab=323),('Chaco','manufactureras'):dict(estab=1328),('Corrientes','manufactureras'):dict(empleados=516),
 ('Capital Federal','tabaco'):dict(va=221863),('Capital Federal','manufactureras'):dict(va=3198268),
 ('Tucuman','vehiculos'):dict(hp_elec_comprada=862),('Tucuman','electrica'):dict(hp_elec_comprada=118),
 ('La Rioja','textiles'):dict(hp_primarios=0),('La Pampa','alimentos'):dict(va=5160),('Comodoro Rivadavia','manufactureras'):dict(hp_elec_comprada=861),
 ('Tierra del Fuego','manufactureras'):dict(estab=26,empleados=29,obreros=498,hp_primarios=1648,hp_elec_comprada=0,va=1959),
 ('Tierra del Fuego','alimentos'):dict(estab=7,empleados=22,obreros=384,hp_primarios=976,hp_elec_comprada=0,va=1449),
 ('Tierra del Fuego','madera'):dict(estab=16,empleados=4,obreros=102,hp_primarios=658,hp_elec_comprada=0,va=428),
 ('Tierra del Fuego','imprenta'):dict(estab=1,empleados=0,obreros=0,hp_primarios=0,hp_elec_comprada=0,va=4),
 ('Tierra del Fuego','vehiculos'):dict(estab=2,empleados=3,obreros=12,hp_primarios=14,hp_elec_comprada=0,va=78)}
mis=dict(empleados=[91,3,8,14,128,18,19,3,5,6,28,0,4],obreros=[608,124,30,83,2113,60,145,35,281,66,545,10,92],hp_primarios=[1715,0,95,27,4737,0,1364,0,247,22,412,3,105])
for c,v in mis.items():
    for g,x in zip(['alimentos','tabaco','textiles','confecciones','madera','imprenta','quimicos','cuero','piedras','metales','vehiculos','electrica','varios'],v):
        OV.setdefault(('Misiones',g),{})[c]=x
sf=[28896,209,611,867,9039,989,2051,12742,2,7,642,3679,9228,22537,494,3848]
for g,x in zip(MAN,sf): OV.setdefault(('Santa Fe',g),{})['hp_elec_comprada']=x
manual=set()
for (j,g),d in OV.items():
    F[j].setdefault(g,{c:0 for c in NEED}); 
    for c,v in d.items():
        if F[j][g].get(c)!=v: manual.add((j,g))
        F[j][g][c]=v
bad=0; rows=[]
for j,gs in F.items():
    m=gs['manufactureras']
    for c in NEED:
        s=sum(gs[g][c] for g in MAN if g in gs)
        if s!=m[c]: bad+=1; print('NO SUMA',j,c,s,m[c])
    for g in MAN:
        if g in gs: rows.append([1946,j,g]+[gs[g][c] for c in NEED]+[1 if (j,g) in manual else 0])
    rows.append([1946,j,'TOTAL MANUFACTURERAS']+[m[c] for c in NEED]+[1 if (j,'manufactureras') in manual else 0])
print('columnas que no suman:',bad,'| filas',len(rows),'| corregidas a mano',len(manual))
tot={c:sum(gs['manufactureras'][c] for gs in F.values()) for c in NEED}; print('pais (suma de jurisdicciones):',tot)
with open('censo1946_jurisdiccion_grupo.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['censo','jurisdiccion','grupo']+NEED+['corregido_a_mano']); w.writerows(rows)
