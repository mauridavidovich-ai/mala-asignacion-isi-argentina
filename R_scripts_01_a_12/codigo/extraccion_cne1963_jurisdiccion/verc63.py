# Montaje de celdas sueltas. Uso: python3 verc63.py salida.png lista.json   (lista de [jur,var,fila,valor,otra_lectura])
import json, sys
from PIL import Image, ImageDraw, ImageFont
from t63 import JUR
D=json.load(open('tab63.json')); PJ={j:p for p,j in JUR.items()}; LV=['estab','personal','obreros','hp_primarios','hp_electricos']
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14); L=json.load(open(sys.argv[2])); NC=3; cw=560; rh=62
out=Image.new('L',(NC*cw,rh*((len(L)+NC-1)//NC)),255); dr=ImageDraw.Draw(out); ims={}
for i,(j,n,k,v,t) in enumerate(L):
    p=PJ[j]+(0 if n in LV else 1)
    if p not in ims: ims={p:Image.open(f'g63/g-{p}.png').convert('L')}
    c=D[j][n][k]; y=int(c[4]); cr=ims[p].crop((max(0,int(c[6])-40),y-22,int(c[7])+40,y+22)); cr=cr.resize((int(cr.width*1.25),int(cr.height*1.25)),Image.LANCZOS)
    x0=(i%NC)*cw; y0=(i//NC)*rh; out.paste(cr.crop((0,0,min(cr.width,330),cr.height)),(x0,y0)); dr.text((x0+335,y0+4),f'{i+1}. {j[:9]} {n[:6]} {k}',font=F,fill=0); dr.text((x0+335,y0+24),f'{v}  | {t}',font=F,fill=0)
out.save(sys.argv[1]); print(out.size,len(L))
