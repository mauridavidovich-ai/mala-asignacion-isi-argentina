# Segunda lectura independiente (tesseract, celda por celda) de las columnas que no se pueden verificar por suma.
import json, sys, numpy as np, cv2, pytesseract, scipy.ndimage as nd
from PIL import Image
from t63 import JUR
S0='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
CFG=f'--tessdata-dir {S0}/tess/best --oem 1 --psm 7 -c tessedit_char_whitelist=0123456789'
D=json.load(open('tab63.json')); S=json.load(open('sol63.json')); PJ={j:p for p,j in JUR.items()}
LV=['estab','personal','obreros','hp_primarios','hp_electricos']; RV=['estab63','sueldos','combustibles','materias','produccion']
todo=[]
for j,d in S.items():
    for n in LV+RV:
        e=d['estab' if n in LV else 'estab63']; c=d[n]; sec=[k for k in map(str,range(20,40)) if e.get(k,0)>0 and k not in c]
        df=c.get('T',0)-sum(v for k,v in c.items() if k!='T')
        if sec and df!=0:
            for k,v in c.items():
                if k in D[j][n] and v!=0: todo.append((j,n,k,v))
part=int(sys.argv[1]); todo=todo[part::2]; pages={}; out=[]
for j,n,k,v in todo:
    p=PJ[j]+(0 if n in LV else 1)
    if p not in pages:
        a=np.array(Image.open(f'g63/g-{p}.png').convert('L')); H,W=a.shape
        bgl=cv2.medianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),31); bgl=cv2.resize(bgl,(W,H),interpolation=cv2.INTER_LINEAR)
        pages={p:np.clip(a.astype(np.int16)-bgl.astype(np.int16)+200,0,255).astype(np.uint8)}
    a=pages[p]; cell=D[j][n][k]; y=int(cell[4]); xl,xr=int(cell[6]),int(cell[7]); c=a[max(0,y-19):y+19,max(0,xl-6):xr+6].copy()
    b=c<150; lab,m=nd.label(b,structure=np.ones((3,3))); kill=np.zeros(c.shape,bool)
    for q,s in enumerate(nd.find_objects(lab)):
        hh=s[0].stop-s[0].start; ww=s[1].stop-s[1].start
        if (hh<13 and ww<13) or hh>34: kill[s]|=(lab[s]==q+1)
    c[nd.binary_dilation(kill,iterations=3)]=200
    im=Image.fromarray(c); pad=Image.new('L',(im.width+80,im.height+40),200); pad.paste(im,(40,20)); pad=pad.resize((pad.width*2,pad.height*2),Image.LANCZOS)
    t=pytesseract.image_to_string(pad,lang='eng',config=CFG).strip().replace(' ','')
    out.append([j,n,k,v,t])
json.dump(out,open(f'seg63_{part}.json','w')); print(part,len(out),sum(1 for o in out if str(o[3])!=o[4]))
