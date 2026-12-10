# Censo 1985, tabulados por jurisdiccion (1c1985_4_2.pdf), cuadro I.T.1.K. Paso 2: ubica las filas de division (y la de total)
# de cada pagina y lee sus doce columnas. Salida: r_<pag>.json
import sys, json, re, numpy as np, pytesseract, scipy.ndimage as nd
from PIL import Image
S='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
CFG=f'--tessdata-dir {S}/tess/best --oem 1 --psm 7'
def pagina(p):
    a=np.array(Image.open(f'p-{p}.png').convert('L')); H,W=a.shape; b=a<140
    # cuerpo del cuadro: debajo de la doble linea del encabezado
    hs=b[:, int(0.1*W):int(0.9*W)].mean(axis=1); yl=[y for y in range(int(0.2*H),int(0.6*H)) if hs[y]>0.5]
    ytop=(max(yl)+4) if yl else int(0.36*H)
    lab,n=nd.label(b[ytop:], structure=np.ones((3,3))); obj=nd.find_objects(lab); cc=[]
    for s in obj:
        h=s[0].stop-s[0].start; w=s[1].stop-s[1].start; cc.append((s[0].start+ytop,s[0].stop+ytop,s[1].start,s[1].stop,h,w))
    dig=[c for c in cc if 14<=c[4]<=30 and 6<=c[5]<=22]
    if len(dig)<20: return dict(p=p,rows=[],bars=[])
    hd=float(np.median([c[4] for c in dig]))
    # barras: componentes angostas y altas
    bars=[c for c in cc if c[5]<=6 and c[4]>=1.15*hd]
    xs=sorted((c[2]+c[3])/2 for c in bars); pk=[]
    for x in xs:
        if pk and x-pk[-1][-1]<8: pk[-1].append(x)
        else: pk.append([x])
    lines=[c for c in cc if c[5]<=8 and c[4]>12*hd]
    pk=[float(np.mean(q)) for q in pk if len(q)>=4]+[ (c[2]+c[3])/2 for c in lines]
    pk=sorted(pk); pk2=[]
    for x in pk:
        if pk2 and x-pk2[-1]<12: continue
        pk2.append(x)
    # renglones con codigo pegado al margen izquierdo (division o TOTAL)
    xl=min(c[2] for c in dig)
    first=pk2[0] if pk2 else 0.11*W
    left=[c for c in cc if c[4]>=0.6*hd and c[4]<=1.6*hd and c[2]<first-0.55*(first-xl) and c[3]<first]
    ys=sorted((c[0]+c[1])/2 for c in left); rows=[]
    for y in ys:
        if rows and y-rows[-1][-1]<0.8*hd: rows[-1].append(y)
        else: rows.append([y])
    out=[]
    for r in rows:
        yc=float(np.mean(r)); y0,y1=int(yc-0.95*hd),int(yc+0.95*hd); band=a[y0:y1].copy(); bb=band<140
        lb,m=nd.label(bb,structure=np.ones((3,3)))
        for k,s in enumerate(nd.find_objects(lb)):
            if s[1].stop-s[1].start<=6 and s[0].stop-s[0].start>=1.15*hd: band[s][lb[s]==k+1]=255
        for x in pk2: band[:,max(0,int(x)-3):int(x)+4]=255
        res=[]
        for sc in (2.0,3.0):
            im=Image.fromarray(band); pad=Image.new('L',(im.width+60,im.height+30),255); pad.paste(im,(30,15)); pad=pad.resize((int(pad.width*sc),int(pad.height*sc)),Image.LANCZOS)
            d=pytesseract.image_to_data(pad,lang='eng',config=CFG,output_type=pytesseract.Output.DICT); cols={}
            for t,l,w,c in zip(d['text'],d['left'],d['width'],d['conf']):
                t=str(t).strip()
                if not t or float(c)<0: continue
                xc=(l+w/2)/sc-30; k=int(np.searchsorted(pk2,xc)); cols.setdefault(k,[]).append((l,t))
            res.append({k:' '.join(t for _,t in sorted(v)) for k,v in cols.items()})
        out.append(dict(y=yc,a=res[0],b=res[1]))
    return dict(p=p,rows=out,bars=pk2,hd=hd,W=W,H=H)
if __name__=='__main__':
    for p in sys.argv[1:]:
        r=pagina(p); json.dump(r,open(f'r_{p}.json','w')); print(p,len(r['bars']),[ (round(x['y']),x['a'].get(0,'')) for x in r['rows']],flush=True)
