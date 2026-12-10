# Uso: python3 ocr54.py <pagina>  -> t_<pagina>.json (texto con posicion) y n_<pagina>_<cfg>.json (numeros)
import sys, json
from PIL import Image, ImageFilter
import pytesseract
p=sys.argv[1]; i=Image.open(f'pg-{p}.png').convert('L')
def run(img,lang,cfg,sc=1.0):
    d=pytesseract.image_to_data(img,lang=lang,config=cfg,output_type=pytesseract.Output.DICT); out=[]
    for t,l,tp,w,h,c in zip(d['text'],d['left'],d['top'],d['width'],d['height'],d['conf']):
        t=str(t).strip()
        if t and float(c)>-1: out.append([t,(l+w)/sc,(tp+h/2)/sc,l/sc])
    return out
json.dump(run(i,'spa','--psm 6'),open(f't_{p}.json','w'))
wl='--psm 6 -c tessedit_char_whitelist=0123456789.-'
json.dump(run(i,'eng',wl),open(f'n_{p}_base.json','w'))
j=i.resize((int(i.width*0.75),int(i.height*0.75)),Image.LANCZOS); json.dump(run(j,'eng',wl,0.75),open(f'n_{p}_s07.json','w'))
j=i.filter(ImageFilter.GaussianBlur(1.2)); json.dump(run(j,'eng',wl),open(f'n_{p}_blur.json','w'))
j=i.resize((int(i.width*1.3),int(i.height*1.3)),Image.LANCZOS); json.dump(run(j,'eng',wl,1.3),open(f'n_{p}_s13.json','w'))
