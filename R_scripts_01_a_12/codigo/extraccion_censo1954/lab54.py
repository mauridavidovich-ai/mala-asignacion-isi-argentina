# Lee la columna de nombres de los grupos (a la izquierda del cuadro) de cada pagina de 1954.
import json, sys, numpy as np
from PIL import Image
import pytesseract
S='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
for p in sys.argv[1:]:
    e=json.load(open(f'i54/e_{p}.json')); m=json.load(open(f'i54/m_{p}.json'))
    x1=e['rules'][0][0]-4 if e['rules'] else m['x0']+100
    i=Image.open(f'i54/pg-{p}.png').convert('L').crop((0,m['y0'],x1,m['y1']))
    d=pytesseract.image_to_data(i,lang='spa',config=f'--tessdata-dir {S}/tess --oem 1 --psm 6',output_type=pytesseract.Output.DICT); L=[]
    for t,l,tp,w,h,cf in zip(d['text'],d['left'],d['top'],d['width'],d['height'],d['conf']):
        t=str(t).strip()
        if t and float(cf)>-1: L.append([t,tp+h/2+m['y0'],l])
    json.dump(L,open(f'i54/lab_{p}.json','w')); print(p,len(L),flush=True)
