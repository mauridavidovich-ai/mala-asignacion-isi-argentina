# Censo industrial de 1954: arma los candidatos por celda a partir de la lectura columna por columna (e_<pag>.json).
import json, re, glob, itertools, collections, numpy as np
exec(open('p54.py').read().split("if __name__")[0])
from nat54 import G as MAN
JUR=['Capital Federal','Buenos Aires','Catamarca','Cordoba','Corrientes','Chaco','Entre Rios','Jujuy','La Pampa','La Rioja','Mendoza','Misiones','Salta','San Juan','San Luis','Santa Fe',
     'Santiago del Estero','Tucuman','Chubut','Formosa','Neuquen','Rio Negro','Santa Cruz','Tierra del Fuego','Comodoro Rivadavia']
RAWMAP=str.maketrans({',':'.','O':'0','o':'0','l':'1','I':'1','S':'5','B':'8','Z':'2'})
FULL=re.compile(r'\d{1,3}(\.\d{3})*')
W={'best':1.2,'full':1.0,'fast13':1.0,'bestraw':0.8,'fullraw':0.8,'sparaw':0.7}
def parse(t,raw):
    """devuelve lista de (valor, peso). Si el numero viene mal formado (grupo de 2 digitos o punto inicial),
    agrega variantes reponiendo un 4, que es el digito que la lectura optica suele perder."""
    t=t.translate(RAWMAP) if raw else t
    lead=t.startswith('.')
    t=t.strip('-_ \'"|').strip('.')
    if not t or re.search(r'[^0-9.]',t): return []
    out=[]
    if FULL.fullmatch(t): out.append((int(t.replace('.','')),1.0 if not lead else 0.6))
    else:
        d=t.replace('.','')
        if d.isdigit() and len(d)<=9: out.append((int(d),0.35))
    gs=t.split('.')
    if lead and all(len(g)==3 for g in gs): out.append((int('4'+''.join(gs)),0.5))
    if len(gs)>=2 and len(gs[0])<=3:
        for k in range(1,len(gs)):
            if len(gs[k])==2 and all(len(g)==3 for i,g in enumerate(gs[1:],1) if i!=k):
                for ins in (gs[k][:0]+'4'+gs[k],gs[k][:1]+'4'+gs[k][1:],gs[k]+'4'):
                    out.append((int(''.join(gs[:k]+[ins]+gs[k+1:])),0.45))
    if len(gs)==1 and len(gs[0])<=2 and not lead: out.append((int(gs[0]+'4'),0.12)); out.append((int('4'+gs[0]),0.12))
    return out
GL=json.load(open('glifos54.json'))
import difflib
SEQ=['total','extractivas','manufactureras']+MAN+['electricidad']
NAMES=[['total'],['industrias extractivas'],['industrias manufactureras'],['alimentos y bebidas'],['tabaco'],['textiles'],['confecciones'],['madera','maderas'],['papel y carton'],
       ['imprenta y publicaciones'],['productos quimicos'],['derivados del petroleo'],['caucho'],['cuero'],['piedras vidrio y ceramica','piedras vidrios y ceramica'],
       ['metales excluida maquinaria'],['vehiculos y maquinaria excluida la electrica','trica','la electrica'],['maquinaria y aparatos electricos'],['varios'],['electricidad y gas']]
def load():
    out=[]; k=-1; last=None
    for f in sorted(glob.glob('i54/e_*.json')):
        p=f.split('_')[-1][:-5]; e=json.load(open(f)); side=e['side']
        if side=='L' and last=='L': side='R'
        if side=='L': k+=1
        last=side; out.append((JUR[k],side,p,e))
    return out
def build(j,side,p,e,log):
    ncol=6 if side=='L' else 8
    st=[s for s in e['strips'] if s['x'][1]-s['x'][0]>110]
    if side=='R' and len(st)==7 and st[0]['x'][0]>1000: st=[dict(x=[st[0]['x'][0]-170,st[0]['x'][0]-12],passes={n:[] for n in st[0]['passes']})]+st
    if len(st)<ncol and len(st)>=3:
        med=float(np.median([s['x'][1]-s['x'][0] for s in st[:-1]])); new=[]
        for s in st:
            w=s['x'][1]-s['x'][0]; k=int(round(w/med)) if s is not st[-1] else 1
            if k<=1: new.append(s); continue
            for i in range(k):
                xa=s['x'][0]+w*i/k; xb=s['x'][0]+w*(i+1)/k
                new.append(dict(x=[xa,xb],passes={n:[t for t in ts if xa<=(t[2]+t[3])/2<xb] for n,ts in s['passes'].items()}))
        st=new
    if len(st)!=ncol:
        # descartar franjas angostas o de etiquetas; si aun asi no coincide, avisar
        if len(st)>ncol: st=st[-ncol:]
        if len(st)!=ncol: log.append((j,side,p,'franjas',len(e['strips']))); return None
    # lineas de cada franja
    L=[]   # (col, pass, y, value, weight)
    for q,s in enumerate(st):
        for n,toks in s['passes'].items():
            ln=[]
            for t,y,xl,xr in sorted(toks,key=lambda z:z[1]):
                if ln and abs(ln[-1][0]-y)<16: ln[-1][1].append((xl,t))
                else: ln.append([y,[(xl,t)]])
            for y,ts in ln:
                txt=''.join(t for _,t in sorted(ts))
                for v,w in parse(txt,'raw' in n): L.append((q,n,y,v,w*W[n]))
    stidx=[e['strips'].index(s0) if s0 in e['strips'] else None for s0 in st]
    for q,si in enumerate(stidx):
        if si is None: continue
        for y,t,cf in GL.get(p,{}).get(str(si),[]):
            d=re.sub(r'\D','',t)
            if d and len(d)<=9: L.append((q,'glifos',y,int(d),4.5 if (cf>=0.75 and t.count('-')<=1) else 2.0))
    ys=sorted((y,w) for q,n,y,v,w in L); cl=[]
    for y,w in ys:
        if cl and y-cl[-1][-1][0]<14: cl[-1].append((y,w))
        else: cl.append([(y,w)])
    cy=[float(np.mean([y for y,w in c])) for c in cl if sum(w for y,w in c)>=4.0]
    # nombres leidos en la columna de la izquierda
    LB=[]
    for t,y,x in sorted(json.load(open(f'i54/lab_{p}.json')),key=lambda z:z[1]):
        if LB and abs(LB[-1][0]-y)<16: LB[-1][1].append((x,t))
        else: LB.append([y,[(x,t)]])
    LB=[(y,re.sub(r'\s+',' ',re.sub(r'[^a-z ]',' ',norm(' '.join(t for _,t in sorted(ts))))).strip()) for y,ts in LB]
    LB=[(y,t) for y,t in LB if len(t.replace(' ',''))>=3]
    def label(y):
        near=[(abs(yy-y),t,yy) for yy,t in LB if abs(yy-y)<20]
        if not near: return '',''
        d,t,yy=min(near)
        prev=[t2 for y2,t2 in LB if 30<yy-y2<75 and not any(abs(y2-c)<20 for c in cy)]
        return t,((prev[-1]+' '+t) if prev else t)
    labs=[label(y) for y in cy]
    def sim(i,k):
        best=0; t,tp=labs[i]
        for nmv in NAMES[k]:
            nw=len(nmv.split())
            for lb in ([t,tp] if SEQ[k]=='vehiculos' else [t]):
                if not lb: continue
                best=max(best,difflib.SequenceMatcher(None,' '.join(lb.split()[:nw]),nmv).ratio())
        return best
    SM=np.array([[sim(i,k) for k in range(len(SEQ))] for i in range(len(cy))])
    rowcells=[[collections.Counter() for _ in range(ncol)] for _ in cy]
    for q,n,y,v,w in L:
        if not cy: break
        i=int(np.argmin([abs(c-y) for c in cy]))
        if abs(cy[i]-y)>15: continue
        rowcells[i][q][v]+=w
    return dict(p=p,cy=cy,SM=SM,rowcells=rowcells,labs=[l[0] for l in labs])
def assign(SM):
    n,mm=SM.shape; S_=np.full((n+1,mm+1),-1e9); S_[0,:]=0; B={}
    for i in range(1,n+1):
        S_[i,0]=S_[i-1,0]-0.45; B[i,0]='x'
        for k in range(1,mm+1):
            sc=SM[i-1,k-1]
            opts=[(S_[i-1,k]-0.45,'x'),(S_[i,k-1],'e'),(S_[i-1,k-1]+(sc if sc>0 else 0.2)-0.25*(0<sc<0.45),'m')]
            S_[i,k],B[i,k]=max(opts)
    i,k=n,mm; mp={}
    while i>0:
        b=B[i,k]
        if b=='m': mp[i-1]=SEQ[k-1]; i-=1; k-=1
        elif b=='e': k-=1
        else: i-=1
    return mp
def finish(r,mp):
    cells={mp[i]:r['rowcells'][i] for i in mp}
    return dict(p=r['p'],cells={g:[[v for v,_ in cc.most_common(6)] for cc in cl] for g,cl in cells.items()},
                score={g:[[round(s,2) for _,s in cc.most_common(6)] for cc in cl] for g,cl in cells.items()},pred={mp[i]:r['cy'][i] for i in mp},labs={mp[i]:r['labs'][i] for i in mp})
def _unused():
    return dict(p=p,cells={g:[[v for v,_ in cc.most_common(6)] for cc in cl] for g,cl in cells.items()},
                score={g:[[round(s,2) for _,s in cc.most_common(6)] for cc in cl] for g,cl in cells.items()},pred=pred,b=b)
if __name__=='__main__':
    log=[]; D={}
    R={}
    for j,side,p,e in load():
        r=build(j,side,p,e,log)
        if r: R.setdefault(j,{})[side]=r
    for j,d in R.items():
        if 'L' in d and 'R' in d and len(d['L']['cy'])==len(d['R']['cy']):
            mp=assign((d['L']['SM']+d['R']['SM'])/2)
            D[j]={'L':finish(d['L'],mp),'R':finish(d['R'],mp)}
        else:
            D[j]={sd:finish(r,assign(r['SM'])) for sd,r in d.items()}
            if len(d)==2: log.append((j,'filas distintas',len(d['L']['cy']),len(d['R']['cy'])))
    json.dump(D,open('cand54b.json','w'))
    print(log); print({j:''.join(sorted(v)) for j,v in D.items()})
