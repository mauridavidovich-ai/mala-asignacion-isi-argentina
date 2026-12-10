import sys, math, json
def rows63(path):
    out={}
    for ln in open(path, encoding='ascii', errors='replace'):
        ln=ln.rstrip('\n')
        if len(ln)<70: continue
        sic=int(ln[0:4]); cl=int(ln[4:8])
        v=[float(ln[10+10*i:20+10*i]) for i in range(6)]
        if sic==1: out[cl]=dict(est=v[0], emp=v[1], pay=v[2], va=v[3])
    return out
def rows72(path, total_code, W=(4,2,1,7,7,8,7,7,8,8,8,8,7,8)):
    out={}
    for ln in open(path, encoding='ascii', errors='replace'):
        ln=ln.rstrip('\n'); p=0; f=[]
        for w in W: f.append(ln[p:p+w]); p+=w
        try: sic=int(f[0]); cl=int(f[1])
        except ValueError: continue
        if sic==total_code:
            try: out[cl]=dict(est=float(f[3]), emp=float(f[4]), pay=float(f[5]), va=float(f[9]))
            except ValueError: pass
    return out
def five(r):
    g=[[1],[2],[3,4],[5],[6,7,8,9,10]]
    res=[]
    for cls in g:
        res.append({k:sum(r[c][k] for c in cls) for k in ('est','emp','pay','va')})
    return res
def stats(r):
    tot=r[0]; f=five(r)
    chk=sum(x['emp'] for x in f)/tot['emp']
    rel=[(x['va']/x['emp'])/(tot['va']/tot['emp']) for x in f]
    sh=[x['emp']/tot['emp'] for x in f]
    m=sum(s*math.log(v) for s,v in zip(sh,rel)); sd=math.sqrt(sum(s*(math.log(v)-m)**2 for s,v in zip(sh,rel)))
    return dict(control=round(chk,4), rel=[round(v,3) for v in rel], emp_share=[round(100*s,1) for s in sh],
                sd_log=round(sd,3), mean_size=round(tot['emp']/tot['est']*(1 if tot['emp']>1e5 else 1000),1),
                share_le9=round(100*(sh[0]+sh[1]),1), share_100=round(100*sh[4],1))
if __name__=='__main__':
    d=sys.argv[1]
    res={1963:stats(rows63(d+'/f2722958.txt')), 1967:stats(rows72(d+'/f2722959.txt',1,(4,3,2,7,7,8,7,7,7,8,8,8,7,7))), 1972:stats(rows72(d+'/f2722960.txt',0))}
    for k,v in res.items(): print(k,v)
    json.dump(res,open(sys.argv[2],'w'),indent=1)
