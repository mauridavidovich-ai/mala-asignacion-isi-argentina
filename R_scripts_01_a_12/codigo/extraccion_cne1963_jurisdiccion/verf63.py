# Muestra una misma celda (variable|fila) en todas las jurisdicciones. Uso: python3 verf63.py salida.png "var|fila" ...
import json, sys
from PIL import Image, ImageDraw, ImageFont
from t63 import JUR
D=json.load(open('tab63.json')); SOL=json.load(open('sol63.json')); PJ={j:p for p,j in JUR.items()}
LV=['estab','personal','obreros','hp_primarios','hp_electricos']
def HX(s,n,c=None):
    if n in s['strips']: return s['strips'][n]['x']
    a=s['strips']['sueldos']['x']; return [a[0]-(a[1]-a[0])-8,a[0]-8]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14); sc=0.62; tiles=[]
for a in sys.argv[2:]:
    n,k=a.split('|'); rows=[]
    for j in D:
        if j=='TOTAL DEL PAIS' and False: continue
        p=PJ[j]+(0 if n in LV else 1); s=json.load(open(f'g63/s_{p}.json'))
        if k not in D[j][n]: continue
        y=D[j][n][k][4]; xa,xb=HX(s,n); im=Image.open(f'g63/g-{p}.png').convert('L')
        cr=im.crop((max(0,xa-18),int(y-22),min(im.width,xb+24),int(y+22))); cr=cr.resize((int(cr.width*sc),int(cr.height*sc)),Image.LANCZOS)
        rows.append((cr,f'{j[:13]} {SOL[j][n].get(k)}'))
    w=max(c.width for c,_ in rows); t=Image.new('L',(w+210,30*len(rows)+22),255); dr=ImageDraw.Draw(t); dr.text((2,2),a,font=F,fill=0)
    for i,(c,l) in enumerate(rows): t.paste(c,(0,22+30*i)); dr.text((w+4,26+30*i),l,font=F,fill=0)
    tiles.append(t)
H=max(t.height for t in tiles); W=sum(t.width+6 for t in tiles); out=Image.new('L',(W,H),255); x=0
for t in tiles: out.paste(t,(x,0)); x+=t.width+6
out.save(sys.argv[1]); print(out.size)
