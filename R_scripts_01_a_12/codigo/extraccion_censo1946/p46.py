import subprocess, re, csv, io, unicodedata, sys, json
S='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
PDF=f'{S}/dl_docs/censo1947_t3.pdf'
JUR=['Capital Federal','Buenos Aires','Catamarca','Cordoba','Corrientes','Entre Rios','Jujuy','La Rioja','Mendoza','Salta','San Juan','San Luis','Santa Fe',
     'Santiago del Estero','Tucuman','Comodoro Rivadavia','Chaco','Chubut','Formosa','La Pampa','Misiones','Neuquen','Rio Negro','Santa Cruz','Tierra del Fuego']
GR=[('total',r'^total'),('extractivas',r'extractiv'),('manufactureras',r'manufacturer'),('alimentos',r'aliment'),('tabaco',r'^tabaco'),('textiles',r'^textil'),
    ('confecciones',r'confecc'),('madera',r'^madera'),('papel',r'^papel'),('imprenta',r'imprenta'),('quimicos',r'qu.mico'),('petroleo',r'petr.leo'),
    ('caucho',r'^caucho'),('cuero',r'^cuero'),('piedras',r'piedras'),('metales',r'^metales'),('vehiculos',r'veh.culos'),('electrica',r'aparatos'),
    ('varios',r'^varios'),('electricidad',r'electricidad y')]
COLS=['estab','empleados','obreros','hp_primarios','hp_elec_comprada','hp_elec_propia','sueldos','materias','combustibles','electricidad','produccion','va']
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').lower()
def words(pg):
    t=subprocess.run(['pdftotext','-tsv','-f',str(pg),'-l',str(pg),PDF,'-'],capture_output=True,text=True).stdout
    w=[]
    for r in t.split('\n')[1:]:
        f=r.split('\t')
        if len(f)<12 or f[0]!='5': continue
        w.append(dict(x=float(f[6]),y=float(f[7]),w=float(f[8]),h=float(f[9]),t=f[11]))
    return w
def lines(w):
    w=sorted(w,key=lambda a:(a['y']+a['h']/2)); L=[]
    for a in w:
        c=a['y']+a['h']/2
        if L and abs(L[-1]['c']-c)<4: L[-1]['w'].append(a); L[-1]['c']=(L[-1]['c']*(len(L[-1]['w'])-1)+c)/len(L[-1]['w'])
        else: L.append(dict(c=c,w=[a]))
    for l in L: l['w'].sort(key=lambda a:a['x'])
    return L
NUM=re.compile(r'^[\d.,\s]+$')
def numtokens(ws):
    """une fragmentos numericos contiguos (1 .528 -> 1528); devuelve (valor, x_derecha, x_izq)"""
    out=[]; cur=None
    for a in ws:
        t=a['t'].strip()
        t2=t.replace('I','1').replace('l','1').replace('O','0').replace('o','0') if re.fullmatch(r'[\dIlOo.,]+',t) and re.search(r'\d',t) else t
        if re.fullmatch(r'[\d.,]+',t2) and re.search(r'\d',t2):
            if cur and a['x']-cur['r']<7.5 and (t2[0] in '.,' or cur['s'][-1] in '.,'):
                cur['s']+=t2; cur['r']=a['x']+a['w']
            else:
                if cur: out.append(cur)
                cur=dict(s=t2,l=a['x'],r=a['x']+a['w'])
        elif t in ('.',',','-','—','*','.,') : continue
        else:
            if cur: out.append(cur); cur=None
    if cur: out.append(cur)
    res=[]
    for c in out:
        d=re.sub(r'\D','',c['s'])
        if d: res.append((int(d),c['r'],c['l'],c['s']))
    return res
tables={}   # jur -> list of (grupo, tokens)
k=-1; cur=None; pagecols={}
for pg in range(73,103):
    L=lines(words(pg)); mode=None; prevlabel=''
    for l in L:
        txt=' '.join(a['t'] for a in l['w']); n=norm(txt)
        if re.search(r'cifras|c1fras',n) and re.search(r'generales|clasificadas',n):
            if 'grupos' in n or ('industria' in n and 'depart' not in n and 'partid' not in n and 'seccion' not in n):
                if 'conclusi' not in n: k+=1
                mode='g'; cur=JUR[k]; tables.setdefault(cur,[]); prevlabel=''
            else: mode='d'
            continue
        if mode!='g': continue
        lab=norm(' '.join(a['t'] for a in l['w'] if not re.fullmatch(r'[\d.,*\-—]+',a['t']))).strip(' .')
        toks=numtokens([a for a in l['w'] if a['x']>150])
        full=(prevlabel+' '+lab).strip()
        g=None
        for name,pat in GR:
            if re.search(pat,lab) or (not re.search(r'[a-z]{4}',lab) and False): g=name; break
        if g is None and prevlabel:
            for name,pat in GR:
                if re.search(pat,full): g=name; break
        if toks and g: tables[cur].append((g,pg,toks)); prevlabel=''
        elif toks and not g: tables[cur].append(('?'+lab[:20],pg,toks)); prevlabel=''
        elif lab: prevlabel=lab if not toks else ''
json.dump(tables,open('t46_raw.json','w'))
print(k+1,'tablas'); 
for j in JUR[:3]:
    for g,pg,t in tables.get(j,[]): print(j,g,pg,[(v) for v,r,l,s in t],[round(r) for v,r,l,s in t])
print({j:len(v) for j,v in tables.items()})
