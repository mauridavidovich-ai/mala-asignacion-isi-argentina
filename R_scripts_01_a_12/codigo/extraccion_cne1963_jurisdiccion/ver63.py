# Arma una imagen con las franjas de las columnas pedidas y, al lado, lo leido. Uso: python3 ver63.py salida.png "jur|var" ...
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from t63 import JUR
D=json.load(open('tab63.json')); SOL=json.load(open('sol63.json')); PJ={j:p for p,j in JUR.items()}
LV=['estab','personal','obreros','hp_primarios','hp_electricos']
def HX(s,n,c=None):
    if n in s['strips']: return s['strips'][n]['x']
    a=s['strips']['sueldos']['x']; return [a[0]-(a[1]-a[0])-8,a[0]-8]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15); sc=0.6; tiles=[]
for a in sys.argv[2:]:
    j,n=a.split('|'); p=PJ[j]+(0 if n in LV else 1); s=json.load(open(f'g63/s_{p}.json')); im=Image.open(f'g63/g-{p}.png').convert('L')
    xa,xb=HX(s,n)
    c=D[j][n]; ys=[v[4] for v in c.values()]; y0=int(min(ys)-45); y1=int(max(ys)+45); xa=max(0,xa-18); xb=min(im.width,xb+22)
    cr=im.crop((xa,y0,xb,y1)); cr=cr.resize((int(cr.width*sc),int(cr.height*sc)),Image.LANCZOS)
    t=Image.new('L',(cr.width+120,cr.height+24),255); t.paste(cr,(0,24)); dr=ImageDraw.Draw(t); dr.text((2,2),f'{j[:14]} {n[:9]}',font=F,fill=0)
    for k,v in c.items():
        val=SOL[j][n].get(k); dr.text((cr.width+4,24+(v[4]-y0)*sc-9),f'{k} {val}',font=F,fill=0)
    tiles.append(t)
H=max(t.height for t in tiles); W=sum(t.width+6 for t in tiles); out=Image.new('L',(W,H),255); x=0
for t in tiles: out.paste(t,(x,0)); x+=t.width+6
out.save(sys.argv[1]); print(out.size)
