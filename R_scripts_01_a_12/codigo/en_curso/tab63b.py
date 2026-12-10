import json, re, numpy as np, collections
CFG=['base','s067','sharp','bin','blur']
MAP=str.maketrans({'O':'0','o':'0','l':'1','I':'1','|':'1','B':'8','Z':'2','z':'2','D':'0','Q':'0','G':'6','b':'6','S':'5','s':'5','?':'7'})
def lines(toks,tol=16):
    toks=sorted(toks,key=lambda a:a[2]); L=[]
    for a in toks:
        if L and abs(L[-1]['y']-a[2])<tol: L[-1]['t'].append(a); L[-1]['y']=np.mean([b[2] for b in L[-1]['t']])
        else: L.append(dict(y=a[2],t=[a]))
    for l in L: l['t'].sort(key=lambda a:a[3])
    return L
def cell_value(toks,pitch):
    """toks: tokens (texto, x_der, y, x_izq) de una celda. Devuelve lista de candidatos (el primero es el preferido)."""
    toks=sorted(toks,key=lambda a:a[3])
    raw=''.join(a[0] for a in toks).translate(MAP)
    if re.search(r'[A-Za-z]{2,}',raw): return []
    D=re.sub(r'\D','',raw)
    if not D: return []
    span=max(a[1] for a in toks)-min(a[3] for a in toks)
    n=int(round((span+3)/pitch))
    seps=len(re.findall(r'\d\D+(?=\d)',raw))
    out=[]
    def drop(d,k):   # quita k separadores leidos como digito
        d=list(d)
        for q in range(k):
            pos=len(d)-4-3*q
            if 0<pos<len(d): del d[pos]
        return ''.join(d)
    S=max(0,(n-1)//4)
    if len(D)==n-S: out.append(int(D))
    elif len(D)==n and S>=1: out.append(int(drop(D,S)))
    elif len(D)==n-S+1 and S>=2: out.append(int(drop(D,1)))
    # alternativas
    if seps==0 and len(D)>=5: out.append(int(drop(D,1)))
    if len(D)>=9: out.append(int(drop(D,2)))
    out.append(int(D))
    res=[]
    for v in out:
        if v not in res: res.append(v)
    return res
def parse(prefix,pg,cen,codex,xmin=None,xmax=None,tolx=34):
    """cen: bordes derechos de las columnas numericas; codex: borde derecho de la columna del codigo"""
    per=[]
    for c in CFG:
        toks=json.load(open(f'i63/{prefix}_{pg}_{c}.json'))
        if xmin is not None: toks=[a for a in toks if a[3]>=xmin and a[1]<=xmax]
        ws=[(a[1]-a[3])/3 for a in toks if re.fullmatch(r'\d{3}',a[0])]
        pitch=float(np.median(ws))*1.04 if len(ws)>10 else 15.0
        for l in lines(toks):
            txt=' '.join(a[0] for a in l['t'])
            kind=None; code=None
            if re.search(r'TOTA|T0TA|OTAL|TOT4',txt.upper()): kind='T'
            else:
                ct=[a for a in l['t'] if abs(a[1]-codex)<40]
                if ct:
                    m=re.fullmatch(r'\D?(\d{2})\D{0,2}',ct[0][0].translate(MAP))
                    if m and 20<=int(m.group(1))<=39: kind='D'; code=int(m.group(1))
                if kind is None:
                    alpha=len(re.findall(r'[A-Za-zÁÉÍÓÚÑ]',txt))
                    kind='H' if alpha>=5 and alpha>len(re.findall(r'\d',txt)) else '?'
            cells=[]
            if kind in 'DT?':
                for j,cx in enumerate(cen):
                    lo=cen[j-1]+tolx if j>0 else codex+tolx
                    ts=[a for a in l['t'] if lo<a[1]<=cx+tolx and not re.search(r'[A-Za-z]{3}',a[0])]
                    cells.append(cell_value(ts,pitch) if ts else [])
            per.append(dict(y=l['y'],cfg=c,kind=kind,code=code,cells=cells,txt=txt))
    return per
def cluster(per,ncol,tol=22):
    per=sorted(per,key=lambda r:r['y']); C=[]
    for r in per:
        if C and abs(C[-1]['y']-r['y'])<tol and r['cfg'] not in C[-1]['cfgs']:
            C[-1]['rows'].append(r); C[-1]['cfgs'].add(r['cfg']); C[-1]['y']=np.mean([q['y'] for q in C[-1]['rows']])
        else: C.append(dict(y=r['y'],rows=[r],cfgs={r['cfg']}))
    out=[]
    for c in C:
        kinds=collections.Counter(r['kind'] for r in c['rows'])
        kind='T' if kinds.get('T',0)>=2 else ('D' if kinds.get('D',0)>=2 else kinds.most_common(1)[0][0])
        codes=collections.Counter(r['code'] for r in c['rows'] if r['code']); code=codes.most_common(1)[0][0] if codes else None
        cc=[]
        for j in range(ncol):
            cnt=collections.Counter()
            for r in c['rows']:
                if r['kind'] in 'DT?' and r['cells'] and r['cells'][j]:
                    for k,v in enumerate(r['cells'][j]): cnt[v]+= 1.0 if k==0 else 0.3
            cc.append([v for v,_ in cnt.most_common(5)])
        out.append(dict(y=float(c['y']),kind=kind,code=code,cells=cc,n=len(c['rows']),txt=c['rows'][0]['txt'][:60]))
    return out
if __name__=='__main__':
    old=json.load(open('rows63_c4.json'))
    allrows=[]
    for pg in range(145,157):
        toks=json.load(open(f'i63/o4_{pg}_base.json'))
        # columnas: bordes derechos por histograma de x_der de tokens numericos
        xs=np.array([a[1] for a in toks if re.fullmatch(r'[\d.,]+',a[0])])
        h,e=np.histogram(xs,bins=np.arange(xs.min()-5,xs.max()+15,10))
        pk=[e[i]+5 for i in range(len(h)) if h[i]>=max(5,0.3*h.max()) and h[i]==max(h[max(0,i-3):i+4])]
        pk=[p for i,p in enumerate(pk) if i==0 or p-pk[i-1]>60]
        if len(pk)!=4: print(pg,'picos',pk); continue
        codex=pk[0]; cen=pk[1:]
        rows=cluster(parse('o4',pg,cen,codex),3)
        for r in rows: r['pg']=pg
        allrows+=rows
        print(pg,'codigo',round(codex),'columnas',[round(x) for x in cen],collections.Counter(r['kind'] for r in rows))
    json.dump(allrows,open('rows63_c4.json','w'))
