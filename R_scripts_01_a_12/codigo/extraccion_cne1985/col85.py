import sys, json, numpy as np
from PIL import Image, ImageOps
import pytesseract
pg=sys.argv[1]
im=Image.open(f"pg-{pg}.png").convert("L"); a=np.array(ImageOps.autocontrast(im)); h,w=a.shape
dark=(a<110)
def detectar(y0,y1,umbral):
    frac=dark[int(h*y0):int(h*y1),:].mean(axis=0); xs=np.where(frac>umbral)[0]; L=[]
    for x in xs:
        if not L or x-L[-1][-1]>6: L.append([x])
        else: L[-1].append(x)
    return [int(np.mean(l)) for l in L]
lines=[]
for (y0,y1,u) in [(0.22,0.92,0.45),(0.22,0.60,0.45),(0.15,0.45,0.5),(0.22,0.92,0.3)]:
    lines=detectar(y0,y1,u)
    if 6<=len(lines)<=8: break
if not (6<=len(lines)<=8) and len(sys.argv)>2:
    lines=[int(x) for x in sys.argv[2].split(",")]
print(pg,"líneas verticales en x =",lines, file=sys.stderr)
b=np.array(im).copy()
for x in lines: b[:,max(0,x-5):x+6]=255          # borrar las líneas verticales
im=Image.fromarray(b)
edges=lines+[w-5]
cols=[(edges[i]+2,edges[i+1]-2) for i in range(len(edges)-1) if edges[i+1]-edges[i]>120]
out=[]
for j,(x0,x1) in enumerate(cols):
    for cfg,scale,thr in [("a",2.0,None),("b",2.5,None),("c",2.0,150),("d",3.0,None)]:
        c=im.crop((x0,int(h*0.12),x1,int(h*0.97)))
        c=ImageOps.autocontrast(c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS))
        if thr: c=c.point(lambda p:255 if p>thr else 0)
        d=pytesseract.image_to_data(c,lang="eng",config="--psm 6 -c tessedit_char_whitelist=0123456789.",output_type=pytesseract.Output.DICT)
        # unir palabras de una misma línea
        rows={}
        for t,l,tp,ww,hh,cf,ln,bl,pa in zip(d["text"],d["left"],d["top"],d["width"],d["height"],d["conf"],d["line_num"],d["block_num"],d["par_num"]):
            t=str(t).strip()
            if t and float(cf)>-1: rows.setdefault((bl,pa,ln),[]).append((l,t,(tp+hh/2)/scale+h*0.12))
        for k,v in rows.items():
            v.sort(); out.append(dict(col=j,cfg=cfg,y=float(np.mean([x[2] for x in v])),text="".join(x[1] for x in v)))
json.dump(dict(cols=cols,items=out),open(f"col_{pg}.json","w"))
