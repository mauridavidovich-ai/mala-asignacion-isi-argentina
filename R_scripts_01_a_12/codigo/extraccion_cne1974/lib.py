import json, re, numpy as np
CFG=["base","s15","bin","sharp"]
NUM=re.compile(r"^\d{1,3}(\.\d{3})*$")
def val(t):
    t=t.strip(".")
    if NUM.match(t): return int(t.replace(".",""))
    if re.fullmatch(r"\d+",t): return int(t)
    return None
def leer(pg, ncol, ymin=330, cen0=None):
    toks={c:json.load(open(f"ocr_{pg}_{c}.json")) for c in CFG}
    # corregir la inclinación de la página: elegir la pendiente que deja las filas más compactas
    base=[(r,y) for t,r,y,l in toks["base"] if y>ymin]
    if len(base)>40:
        R=np.array([b[0] for b in base]); Y=np.array([b[1] for b in base]); best=(None,-1)
        for s in np.arange(-0.012,0.0121,0.0005):
            h,_=np.histogram(Y-s*(R-1700),bins=np.arange(0,2500,5)); sc=(h.astype(float)**2).sum()
            if sc>best[1]: best=(s,sc)
        s=best[0]
        for c in CFG: toks[c]=[[t,r,y-s*(r-1700),l] for t,r,y,l in toks[c]]
    # centros de columna: filas con ncol números en alguna lectura
    full=[]
    for c in CFG:
        rows={}
        for t,r,y,l in toks[c]:
            if y>ymin and val(t) is not None: rows.setdefault(round(y/18),[]).append(r)
        full+=[sorted(v) for v in rows.values() if len(v)==ncol]
    if len(full)<3 and cen0 is None: return None,[]
    cen=np.median(np.array(full),axis=0) if len(full)>=3 else np.array(cen0)
    pool=sorted((y,c,t,r) for c in CFG for (t,r,y,l) in toks[c] if y>ymin)
    rows=[]; cur=[]; y0=None
    for y,c,t,r in pool:
        if y0 is None or y-y0<=17: cur.append((y,c,t,r))
        else: rows.append(cur); cur=[(y,c,t,r)]
        if len(cur)==1: y0=y
    if cur: rows.append(cur)
    out=[]
    for rw in rows:
        cand={j:[] for j in range(ncol)}
        for y,c,t,r in rw:
            j=int(np.argmin(abs(cen-r)))
            if abs(cen[j]-r)<=70:
                v=val(t)
                if v is not None: cand[j].append(v)
                elif j>=1 and re.fullmatch(r"[\d.]+",t):
                    s=t.strip(".")
                    for k in range(1,len(s)):
                        a,b=s[:k],s[k:]
                        if NUM.match(a) and NUM.match(b) and "." in b: cand[j-1].append(int(a.replace(".",""))); cand[j].append(int(b.replace(".","")))
        if sum(len(v)>0 for v in cand.values())>=2: out.append(dict(page=int(pg),y=float(np.mean([x[0] for x in rw])),cand=cand))
    return cen,out
def uniq(v): return sorted(set(v),key=lambda x:(-v.count(x),x))
