import json, re, unicodedata, numpy as np, collections, itertools, glob
GR=[('total',r'^tota|^total'),('extractivas',r'extract'),('manufactureras',r'manufact'),('alimentos',r'aliment'),('tabaco',r'^tab|tabaco'),('textiles',r'textil|extil'),
    ('confecciones',r'confec'),('madera',r'^made|madera'),('papel',r'papel|cart'),('imprenta',r'imprent|public'),('quimicos',r'qu.mic|productos q'),('petroleo',r'petr|derivad'),
    ('caucho',r'^cauc|caucho'),('cuero',r'^cuer|cuero'),('piedras',r'piedr|vidri|cer.mic'),('metales',r'^metal|metales'),('vehiculos',r'veh.cul'),('electrica',r'aparatos|maquinaria y a'),
    ('varios',r'^vari|varios'),('electricidad',r'electricidad|y gas')]
ORD=[g for g,_ in GR]; MAN=ORD[3:19]
CFG=['base','s07','blur','s13']
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').lower()
def lines(toks,tol=16):
    toks=sorted(toks,key=lambda a:a[2]); L=[]
    for a in toks:
        if L and abs(L[-1]['y']-a[2])<tol: L[-1]['t'].append(a); L[-1]['y']=float(np.mean([b[2] for b in L[-1]['t']]))
        else: L.append(dict(y=a[2],t=[a]))
    for l in L: l['t'].sort(key=lambda a:a[3])
    return L
NUMRE=re.compile(r"^\d{1,3}(\.\d{3})*$")
def val(t):
    t=t.strip(".-")
    if NUMRE.match(t): return int(t.replace(".",""))
    if re.fullmatch(r"\d{1,4}",t): return int(t)
    return None
def page(p):
    T=json.load(open(f'i54/t_{p}.json')); L=lines(T)
    H=max(a[2] for a in T) if T else 0
    hdr=[]; top=''
    for l in L:
        txt=' '.join(a[0] for a in l['t']); n=norm(txt)
        if l['y']<330 and re.search(r'[a-z]{5}',n) and not top: top=txt
        if re.search(r'cuadr|cifras gener|clasificad',n): hdr.append((l['y'],'g' if re.search(r'grup|industr',n) else 'o',txt))
    return L,hdr,top
def table(p):
    L,hdr,top=page(p)
    g=[h for h in hdr if h[1]=='g']
    if not g: return None
    y0=g[0][0]; later=[h[0] for h in hdr if h[0]>y0+60 and h[1]=='o']; y1=min(later) if later else 1e9
    rows=[]; prev=''
    for l in L:
        if not (y0+25<l['y']<y1-25): continue
        txt=' '.join(a[0] for a in l['t']); lab=norm(' '.join(a[0] for a in l['t'] if a[1]<1150 and not re.fullmatch(r'[\d.,\-|\[\]]+',a[0])))
        lab=re.sub(r'[^a-z ]',' ',lab); lab=re.sub(r'\s+',' ',lab).strip()
        nd=len(re.findall(r'\d',''.join(a[0] for a in l['t'] if a[3]>900)))
        gname=None
        for name,pat in GR:
            if re.search(pat,lab) or (prev and re.search(pat,prev+' '+lab) and name=='vehiculos'): gname=name; break
        if nd>=1 or re.search(r'[-–—]',txt): rows.append(dict(y=l['y'],g=gname,lab=lab[:28])); prev=''
        else: prev=lab
    # numeros
    cand=[]
    for c in CFG:
        N=json.load(open(f'i54/n_{p}_{c}.json'))
        cand+=[(c,t,r,y,x) for t,r,y,x in N if y0+25<y<y1-25 and x>850]
    return dict(p=p,top=top,rows=rows,cand=cand,y0=y0,y1=y1)
def centers(tb,ncols):
    per=collections.defaultdict(list)
    for c,t,r,y,x in tb['cand']:
        if val(t) is not None: per[(c,round(y/22))].append(r)
    full=[sorted(v) for v in per.values() if len(v)==ncols]
    return (np.median(np.array(full),axis=0),len(full)) if len(full)>=3 else (None,len(full))
def build(tb):
    c8,n8=centers(tb,8); c6,n6=centers(tb,6)
    side='R' if (c8 is not None and n8>=n6) else 'L'; cen=c8 if side=='R' else c6
    if cen is None: return side,None,None
    out=[]
    for r in tb['rows']:
        cells=[[] for _ in cen]
        for c,t,x,y,xl in tb['cand']:
            if abs(y-r['y'])>17: continue
            j=int(np.argmin(abs(cen-x)))
            if abs(cen[j]-x)>45: continue
            v=val(t)
            if v is not None: cells[j].append(v)
            elif re.fullmatch(r'[\d.]+',t):
                d=re.sub(r'\D','',t)
                if d: cells[j].append(int(d))
        cc=[]
        for cl in cells:
            cnt=collections.Counter(cl); cc.append([v for v,_ in cnt.most_common(4)])
        out.append(dict(g=r['g'],lab=r['lab'],y=r['y'],cells=cc))
    return side,cen,out
if __name__=='__main__':
    res=[]
    for f in sorted(glob.glob('i54/t_*.json')):
        p=f.split('_')[-1][:-5]; tb=table(p)
        if tb is None: continue
        side,cen,rows=build(tb)
        if rows is None: print(p,'sin columnas',tb['top'][:30]); continue
        res.append(dict(p=p,top=tb['top'],side=side,rows=rows))
        print(p,side,len(rows),'|',tb['top'][:28],'|',' '.join((r['g'] or '?')[:4] for r in rows))
    json.dump(res,open('rows54.json','w'))
