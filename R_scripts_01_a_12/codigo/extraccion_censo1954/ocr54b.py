# Segunda lectura de 1954: recorta la zona numerica del cuadro por grupos y la lee con varios modelos.
# Uso: python3 ocr54b.py  (procesa todas las paginas con cuadro por grupos) -> i54/m_<pag>.json
import json, sys, os, glob, re
from PIL import Image
import pytesseract
exec(open('p54.py').read().split("if __name__")[0])
S='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
WL=' -c tessedit_char_whitelist=0123456789.-'
PASSES=[('fast','--psm 6'+WL,1.0),('full',f'--tessdata-dir {S}/tess --oem 1 --psm 6'+WL,1.0),('best',f'--tessdata-dir {S}/tess/best --oem 1 --psm 6'+WL,1.0),
        ('best075',f'--tessdata-dir {S}/tess/best --oem 1 --psm 6'+WL,0.75),('bestraw',f'--tessdata-dir {S}/tess/best --oem 1 --psm 6',1.0),('full13',f'--tessdata-dir {S}/tess --oem 1 --psm 6'+WL,1.3)]
def run(img,cfg,sc,x0,y0):
    if sc!=1.0: img=img.resize((int(img.width*sc),int(img.height*sc)),Image.LANCZOS)
    d=pytesseract.image_to_data(img,lang='eng',config=cfg,output_type=pytesseract.Output.DICT); out=[]
    for t,l,tp,w,h,c in zip(d['text'],d['left'],d['top'],d['width'],d['height'],d['conf']):
        t=str(t).strip()
        if t and float(c)>-1: out.append([t,(l+w)/sc+x0,(tp+h/2)/sc+y0,l/sc+x0])
    return out
pages=sys.argv[1:] or [f.split('_')[-1][:-5] for f in sorted(glob.glob('i54/t_*.json'))]
for p in pages:
    if os.path.exists(f'i54/m_{p}.json'): continue
    tb=table(p)
    if tb is None: continue
    T=json.load(open(f'i54/t_{p}.json')); head=norm(' '.join(a[0] for a in T if a[2]<tb['y0']))
    side='R' if re.search(r'sueldo|materias|agregad|combust',head) else 'L'
    i=Image.open(f'i54/pg-{p}.png').convert('L'); W,H=i.size
    x0=900 if side=='L' else 600; y0=int(tb['y0']+20); y1=int(min(tb['y1']-15,H-10))
    c=i.crop((x0,y0,W,y1))
    out={n:run(c,cfg,sc,x0,y0) for n,cfg,sc in PASSES}
    json.dump(dict(side=side,x0=x0,y0=y0,y1=y1,passes=out),open(f'i54/m_{p}.json','w'))
    print(p,side,{k:len(v) for k,v in out.items()},flush=True)
