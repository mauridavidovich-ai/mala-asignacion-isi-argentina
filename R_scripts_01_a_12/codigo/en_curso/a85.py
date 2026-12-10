# Censo 1985, tabulados por jurisdiccion, cuadro I.T.1.K (division y escala de ocupacion). Paso 1: lectura de pagina entera.
import sys, json, pytesseract
from PIL import Image
S='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
for p in sys.argv[1:]:
    im=Image.open(f'p-{p}.png'); d=pytesseract.image_to_data(im,lang='eng',config=f'--tessdata-dir {S}/tess/best --oem 1 --psm 6',output_type=pytesseract.Output.DICT)
    W=[[t,l,tp,w,h] for t,l,tp,w,h,c in zip(d['text'],d['left'],d['top'],d['width'],d['height'],d['conf']) if str(t).strip() and float(c)>-1]
    json.dump(dict(size=im.size,words=W),open(f'w_{p}.json','w')); print(p,len(W),flush=True)
