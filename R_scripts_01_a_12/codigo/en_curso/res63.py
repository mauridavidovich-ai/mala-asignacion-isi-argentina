import json, itertools
JUR=['Capital Federal','Buenos Aires','Partidos del Gran Buenos Aires','Demas partidos de Buenos Aires','Catamarca','Cordoba','Corrientes','Chaco','Chubut','Entre Rios','Formosa','Jujuy','La Pampa','La Rioja',
     'Mendoza','Misiones','Neuquen','Rio Negro','Salta','San Juan','San Luis','Santa Cruz','Santa Fe','Santiago del Estero','Tucuman','Tierra del Fuego']
def blocks(rows):
    B=[]; cur=[]
    for r in rows:
        if r['kind']=='D':
            if cur and r['code'] is not None and r['code']<=cur[-1]['code']: B.append((cur,None)); cur=[]
            cur.append(r)
        elif r['kind']=='T': B.append((cur,r)); cur=[]
    if cur: B.append((cur,None))
    return B
def solve(vals,total,alts,maxk=2):
    """vals: elegidos; alts: alternativas por celda; busca cambiar hasta maxk celdas para que la suma de total"""
    s=sum(vals)
    if total is None or s==total: return vals,True
    n=len(vals)
    for i in range(n):
        for a in alts[i]:
            if s-vals[i]+a==total:
                v=list(vals); v[i]=a; return v,True
    if maxk>=2:
        opt=[(i,a) for i in range(n) for a in alts[i]]
        for (i,a),(j,b) in itertools.combinations(opt,2):
            if i!=j and s-vals[i]-vals[j]+a+b==total:
                v=list(vals); v[i]=a; v[j]=b; return v,True
    return vals,False
if __name__=='__main__':
    rows=json.load(open('rows63_c4.json'))
    B=blocks(rows); print(len(B),'bloques')
    out={}
    for k,(rs,t) in enumerate(B):
        j=JUR[k] if k<len(JUR) else f'extra{k}'
        codes=[r['code'] for r in rs]
        msg=[]
        res={r['code']:[ (r['cells'][c][0] if r['cells'][c] else 0) for c in range(3)] for r in rs}
        for c in range(3):
            tot=t['cells'][c][0] if t and t['cells'][c] else None
            vals=[res[r['code']][c] for r in rs]; alts=[r['cells'][c][1:4]+([0] if r['cells'][c] else []) for r in rs]
            v,ok=solve(vals,tot,alts)
            if not ok and t:
                for ta in t['cells'][c][1:3]:
                    v2,ok2=solve(vals,ta,alts,maxk=1)
                    if ok2: v,ok,tot=v2,True,ta; break
            for r,x in zip(rs,v): res[r['code']][c]=x
            if not ok: msg.append(f"col{c}: suma {sum(v)} vs total {tot} (dif {sum(v)-(tot or 0)})")
        out[j]=dict(rows=res,total=[t['cells'][c][0] if t and t['cells'][c] else None for c in range(3)],pg=rs[0]['pg'] if rs else None,y=[rs[0]['y'],t['y'] if t else rs[-1]['y']] if rs else None)
        dup=len(codes)!=len(set(codes)) or codes!=sorted(codes)
        print(f"{j:32s} pag {rs[0]['pg'] if rs else '-'} filas {len(rs):2d} {'CODIGOS?' if dup else ''} | {' ; '.join(msg) if msg else 'OK'}")
    json.dump(out,open('c4_63.json','w'))
    tot=[sum(sum(v[c] for v in o['rows'].values()) for j,o in out.items() if j not in ('Buenos Aires',)) for c in range(3)]
    print('pais sin duplicar Buenos Aires:',tot,'impreso: 142966 (143.057 en resultados generales) 1099262 220855')
