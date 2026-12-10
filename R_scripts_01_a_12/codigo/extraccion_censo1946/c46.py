import json, re, difflib, itertools, sys
src=open('p46.py').read().split("tables={}")[0]; exec(src)
ORD=[g for g,_ in GR]; MAN=ORD[3:19]
FULL={'total':'total','extractivas':'industrias extractivas','manufactureras':'industrias manufactureras','alimentos':'alimentos y bebidas','tabaco':'tabaco','textiles':'textiles',
'confecciones':'confecciones','madera':'madera','papel':'papel y carton','imprenta':'imprenta y publicaciones','quimicos':'productos quimicos','petroleo':'derivados del petroleo',
'caucho':'caucho','cuero':'cuero','piedras':'piedras, vidrio y ceramica','metales':'metales, exclusive maquinaria','vehiculos':'vehiculos y maquinaria (excluida la electrica)',
'electrica':'maquinaria y aparatos electricos','varios':'varios','electricidad':'electricidad y gas'}
CFG=['base','s07','blur','psm4']
NUMRE=re.compile(r"^\d{1,3}(\.\d{3})*$")
def val(t):
    t=t.strip(".")
    if NUMRE.match(t): return int(t.replace(".",""))
    if re.fullmatch(r"\d+",t): return int(t)
    return None
def tess(pg):
    out=[]
    for c in CFG:
        for t,r,y,l in json.load(open(f'i46/o_pg-{pg:03d}_{c}.json')):
            out.append((c,t,r*72/300,y*72/300,l*72/300))
    return out
rows={}   # jur -> list of dict(g, pg, y, emb tokens)
k=-1; cur=None
for pg in range(73,103):
    L=lines(words(pg)); mode=None; prevlabel=''
    for l in L:
        txt=' '.join(a['t'] for a in l['w']); n=norm(txt)
        if re.search(r'cifras|c1fras',n) and re.search(r'generales|clasificadas',n):
            if 'grupos' in n or ('industria' in n and 'depart' not in n and 'partid' not in n and 'seccion' not in n):
                if 'conclusi' not in n: k+=1
                mode='g'; cur=JUR[k]; rows.setdefault(cur,[]); prevlabel=''
            else: mode='d'
            continue
        if mode!='g': continue
        lab=norm(' '.join(a['t'] for a in l['w'] if not re.fullmatch(r'[\d.,*\-—]+',a['t']))).strip(' .')
        toks=numtokens([a for a in l['w'] if a['x']>150])
        full=(prevlabel+' '+lab).strip(); g=None
        for name,pat in GR:
            if re.search(pat,lab): g=name; break
        if g is None and prevlabel:
            for name,pat in GR:
                if re.search(pat,full): g=name; break
        dsh=[x['x']+x['w'] for x in l['w'] if x['x']>150 and re.fullmatch(r'[-—–_~]+',x['t'])]
        if toks: rows[cur].append(dict(g=g or '?'+lab[:20],pg=pg,y=l['c'],t=toks,dash=dsh)); prevlabel=''
        elif lab: prevlabel=lab
cand={}; LOG=[]
for j,rs in rows.items():
    ref={}
    for r in rs:
        if len(r['t'])==12 and r['pg'] not in ref: ref[r['pg']]=[x[1] for x in r['t']]
    pos=-1; lastref=None; cand[j]={}
    for i,r in enumerate(rs):
        g=r['g']
        if g.startswith('?'):
            lab=g[1:]; nxt=len(ORD)
            for r2 in rs[i+1:]:
                if not r2['g'].startswith('?') and ORD.index(r2['g'])>pos: nxt=ORD.index(r2['g']); break
            cnd=ORD[pos+1:nxt]
            if not cnd or not lab or re.search(r'estableci|personal|pleados',lab): continue
            sc=[(difflib.SequenceMatcher(None,lab,FULL[c][:len(lab)+3]).ratio()+difflib.SequenceMatcher(None,lab,FULL[c][-len(lab)-2:]).ratio(),c) for c in cnd]
            g=max(sc)[1]
        if ORD.index(g)<=pos: continue
        pos=ORD.index(g)
        rf=ref.get(r['pg']) or lastref or [176,206,236,265,295,325,361,398,435,471,508,544]
        lastref=rf
        sh=r['t'][-1][1]-rf[-1] if abs(r['t'][-1][1]-rf[-1])<8 else 0
        d={c:[] for c in COLS}; dash=set()
        for xx in r.get('dash',[]):
            c=min(range(12),key=lambda q:abs(rf[q]+sh-xx))
            if abs(rf[c]+sh-xx)<=12: dash.add(COLS[c])
        for v,x,l,s in r['t']:
            c=min(range(12),key=lambda q:abs(rf[q]+sh-x))
            if abs(rf[c]+sh-x)<=10: d[COLS[c]].append(v)
        for cfg,t,x,y,l in tess(r['pg']):
            if abs(y-r['y'])>3.6: continue
            c=min(range(12),key=lambda q:abs(rf[q]+sh-x))
            if abs(rf[c]+sh-x)>10: continue
            v=val(t)
            if v is not None: d[COLS[c]].append(v)
            elif re.fullmatch(r"[\d.]+",t) and c>=1:
                s=t.strip(".")
                for q in range(1,len(s)):
                    a,b=s[:q],s[q:]
                    if (NUMRE.match(a) or a.isdigit()) and NUMRE.match(b) and abs(len(b)-len(a))<5:
                        d[COLS[c-1]].append(int(a.replace(".",""))); d[COLS[c]].append(int(b.replace(".",""))); break
        emb={}
        for v,x,l,s2 in r['t']:
            c=min(range(12),key=lambda q:abs(rf[q]+sh-x))
            if abs(rf[c]+sh-x)<=10: emb[COLS[c]]=v
        for c in COLS:
            if c in dash and c not in emb: d[c]=[]
            elif c not in emb and len(d[c])<=1: d[c]=[]          # un solo voto optico en una celda vacia: se descarta
            elif c in emb: d[c].append(emb[c])                    # la capa de texto pesa doble (posicion segura)
        cand[j][g]={c:sorted(set(v),key=lambda z:(-v.count(z),z)) for c,v in d.items()}
        cand[j][g]['_n']={c:[v.count(z) for z in sorted(set(v),key=lambda z:(-v.count(z),z))] for c,v in d.items()}
json.dump(cand,open('cand46.json','w'))
# resolucion
def best(c): return c[0] if c else 0
final={}; prob=[]
for j,gs in cand.items():
    final[j]={}
    for g,d in gs.items():
        f={c:best(d[c]) for c in COLS}
        # identidad del valor agregado
        if g not in ('total','extractivas','manufactureras','electricidad') or True:
            ok=f['va']==f['produccion']-f['materias']-f['combustibles']-f['electricidad']
            if not ok:
                opts=[d[c][:3] or [0] for c in ['produccion','materias','combustibles','electricidad','va']]
                sol=[o for o in itertools.product(*opts) if o[4]==o[0]-o[1]-o[2]-o[3]]
                if sol:
                    s=sol[0]; f.update(dict(produccion=s[0],materias=s[1],combustibles=s[2],electricidad=s[3],va=s[4])); ok=True
            f['id_ok']=ok
        final[j][g]=f
    # sumas por columna
    m=final[j].get('manufactureras')
    for c in COLS:
        if not m: break
        gl=[g for g in MAN if g in final[j]]
        s=sum(final[j][g][c] for g in gl)
        if s==m[c]: continue
        # buscar una alternativa en una sola celda (incluye el total)
        fixed=False
        for g in gl+['manufactureras']:
            for alt in gs[g][c][1:4]:
                if g=='manufactureras':
                    if s==alt: m[c]=alt; fixed=True
                elif s-final[j][g][c]+alt==m[c]:
                    final[j][g][c]=alt; fixed=True
                if fixed: break
            if fixed: break
        if not fixed: prob.append((j,c,s,m[c],s-m[c]))
    for g in MAN:
        f=final[j].get(g)
        if f and f['va']!=f['produccion']-f['materias']-f['combustibles']-f['electricidad']: prob.append((j,g,'identidad VA',f['va'],f['produccion']-f['materias']-f['combustibles']-f['electricidad']))
json.dump(final,open('final46.json','w'))
print(len(prob),'problemas')
for p in prob: print(p)
print({j:len([g for g in MAN if g in v]) for j,v in final.items()})
