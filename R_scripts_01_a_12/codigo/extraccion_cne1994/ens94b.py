import sys, re, json, itertools, numpy as np, pandas as pd
COLS=["locales","p_tot","p_asal","p_noasal","ci_tot","ci_mat","ci_serv","ci_otros","va_tot","rem","imp","otros","vbp"]
PAIRS=[(2,3),(4,5),(6,10),(11,25),(26,40),(41,50),(51,150),(151,250),(251,400)]
def nums(s):
    s=s.replace("§","5").replace(",",".")
    return [int(t.replace(".","")) for t in re.findall(r"(?<![\w.])(?:\d{1,3}(?:\.\d{3})+|\d+)(?![\w])",s)]
WORD=re.compile(r"\S*(?:p[ae]d|mad)\S*",re.I)
def split_size(line):
    """devuelve (indice_tamaño o None, resto) si la línea es una fila de tamaño"""
    if not re.match(r"^(Hast|De\b|Da\b|Do\b|Oe\b|0e\b|M[aáe]s|D[eao]\d)",line,re.I): return None
    m=WORD.search(line)
    if not m or m.start()>32: return None
    lab,rest=line[:m.end()],line[m.end():]
    l=lab.lower()
    if l.startswith("hast"): return 0,rest
    if re.match(r"^m\S*\s+de",l) : return 10,rest
    d=[int(x) for x in re.findall(r"\d+",lab.replace("S","5").replace("§","5").replace("O","0"))]
    best=None;score=0
    for k,(a,b) in enumerate(PAIRS):
        sc=(len(d)>0 and d[0]==a)*2+(len(d)>1 and d[-1]==b)*2+(a in d)+(b in d)
        if sc>score: best,score=k+1,sc
    return (best if score>=2 else -99),rest
def parse(path):
    P=json.load(open(path)); rows={}; divs=list(range(15,37)); k=-1; cur=None; nh=0; last=-1
    for pg in P:
        for line in pg["text"].split("\n"):
            line=line.strip()
            if not line: continue
            r=split_size(line)
            if r:
                if cur is None: continue
                sz,rest=r
                if sz==-99: sz=last+1 if last<9 else None
                if sz is None: continue
                v=nums(rest); last=sz
                rows[(cur,sz)]=v if len(v)==13 else rows.get((cur,sz))
                continue
            m=re.match(r"^([\d$isIlSO]{2})[.\-:]?\s+(.*)$",line)
            if m and len(nums(m.group(2)))>=8:
                k+=1; nh+=1; cur=divs[k] if k<len(divs) else None; last=-1
                v=nums(m.group(2)); rows[(cur,-1)]=v if len(v)==13 else None
    assert nh==22,(path,nh)
    return rows
runs=[parse(p) for p in sys.argv[2:]]
keys=sorted(set().union(*[set(r) for r in runs]))
recs=[]
for k in keys:
    cands=[r.get(k) for r in runs if r.get(k)]
    rec=dict(div=k[0],size=k[1],ok_emp=False,ok_va=False,ok_rem=False)
    if cands:
        cols=[sorted(set(c[j] for c in cands),key=lambda x:-sum(c[j]==x for c in cands)) for j in range(13)]
        v=[cols[j][0] for j in range(13)]
        emp=[c for c in itertools.product(cols[1],cols[2],cols[3]) if c[0]==c[1]+c[2]]
        ci=[c for c in itertools.product(cols[4],cols[5],cols[6],cols[7]) if c[0]==c[1]+c[2]+c[3]]
        va=[c for c in itertools.product(cols[8],cols[9],cols[10],cols[11]) if abs(c[0]-(c[1]+c[2]+c[3]))<=1]
        if emp: v[1:4]=emp[0]; rec["ok_emp"]=True
        done=False
        for a in va:
            for c in ci:
                for t in cols[12]:
                    if abs(t-(a[0]+c[0]))<=1: v[8:12]=a; v[4:8]=c; v[12]=t; rec.update(ok_va=True,ok_rem=True); done=True; break
                if done: break
            if done: break
        if not done:
            if va: v[8:12]=va[0]; rec.update(ok_va=True,ok_rem=True)
            if ci: v[4:8]=ci[0]
            if not va and ci:
                for t in cols[12]:
                    for x in cols[8]:
                        if abs(t-(ci[0][0]+x))<=1: v[8]=x; v[12]=t; rec["ok_va"]=True
        rec.update(dict(zip(COLS,v)))
    recs.append(rec)
df=pd.DataFrame(recs).sort_values(["div","size"]).reset_index(drop=True)
# --- reparación con los totales de la división
log=[]
for d,g in df.groupby("div"):
    t=g[g["size"]==-1].iloc[0]; s=g[g["size"]>=0]
    for c,flag in [("p_tot","ok_emp"),("va_tot","ok_va"),("rem","ok_rem")]:
        if not t[flag] or pd.isna(t[c]): continue
        bad=s[~s[flag]]
        if len(bad)==1:
            i=bad.index[0]; val=t[c]-s.loc[s[flag],c].sum()
            if val>=0: df.loc[i,c]=val; df.loc[i,flag]=True; log.append((int(d),int(df.loc[i,"size"]),c,int(val)))
print("reparadas con el total de la división:",len(log))
tot=df[df["size"]>=0]
print("celdas división x tamaño:",len(tot),"| empleo verificado:",int(tot.ok_emp.sum()),"| VA verificado:",int(tot.ok_va.sum()),"| remuneraciones verificadas:",int(tot.ok_rem.sum()),"| las tres:",int((tot.ok_emp&tot.ok_va&tot.ok_rem).sum()))
for d,g in df.groupby("div"):
    t=g[g["size"]==-1].iloc[0]; s=g[g["size"]>=0]
    res=[]
    for c,flag in [("p_tot","ok_emp"),("va_tot","ok_va"),("rem","ok_rem")]:
        if s[flag].all() and t[flag]: res.append("OK" if abs(s[c].sum()-t[c])<=6 else "dif %+d"%(s[c].sum()-t[c]))
        else: res.append("%d sin verificar"%(~s[flag]).sum())
    print(int(d),"filas",len(s),"| empleo:",res[0],"| VA:",res[1],"| rem:",res[2])
df.to_csv(sys.argv[1],index=False)
