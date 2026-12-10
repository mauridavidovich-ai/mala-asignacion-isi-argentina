# Lectura de 1954 columna por columna: detecta las lineas verticales del cuadro y lee cada columna por separado.
import json, sys, os, numpy as np, cv2
from PIL import Image
import pytesseract
S='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
WL=' -c tessedit_char_whitelist=0123456789.-'
B=f'--tessdata-dir {S}/tess/best --oem 1 --psm 6'; F=f'--tessdata-dir {S}/tess --oem 1 --psm 6'
PASSES=[('best',B+WL,'eng',1.0),('full',F+WL,'eng',1.0),('bestraw',B,'eng',1.0),('fullraw',F,'eng',1.0),('fast13','--psm 6'+WL,'eng',1.3),('sparaw','--psm 6','spa',1.0)]
def reglas(a):
    b=((a<128)*255).astype(np.uint8)
    v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((60,1),np.uint8)); h=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,60),np.uint8))
    v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((30,1),np.uint8))
    s=np.convolve((v>0).sum(axis=0).astype(float),np.ones(11),'same'); xs=np.where(s>0.30*a.shape[0])[0]; R=[]
    for x in xs:
        if R and x-R[-1][-1]<=16: R[-1].append(x)
        else: R.append([x])
    v=cv2.dilate(v,np.ones((1,3),np.uint8))
    m=cv2.dilate(((v>0)|(h>0)).astype(np.uint8),np.ones((3,3),np.uint8))
    out=a.copy(); out[m>0]=255
    return [(int(r[0]),int(r[-1])) for r in R],out
if __name__=='__main__':
    for p in sys.argv[1:]:
        if os.path.exists(f'i54/e_{p}.json'): continue
        m=json.load(open(f'i54/m_{p}.json')); x0,y0,y1=m['x0'],m['y0'],m['y1']
        a=np.array(Image.open(f'i54/pg-{p}.png').convert('L')); H,W=a.shape
        R,cl=reglas(a[y0:y1,x0:W]); strips=[]
        edges=[r for r in R]+[(cl.shape[1]-1,cl.shape[1]-1)]
        for i in range(len(edges)-1):
            xa,xb=edges[i][1]+3,edges[i+1][0]-3
            if xb-xa<70: continue
            c=Image.fromarray(cl[:,xa:xb]); pad=Image.new('L',(c.width+100,c.height+40),255); pad.paste(c,(50,20)); res={}
            for n,cfg,lang,sc in PASSES:
                img=pad if sc==1.0 else pad.resize((int(pad.width*sc),int(pad.height*sc)),Image.LANCZOS)
                d=pytesseract.image_to_data(img,lang=lang,config=cfg,output_type=pytesseract.Output.DICT); L=[]
                for t,l,tp,w,h,cf in zip(d['text'],d['left'],d['top'],d['width'],d['height'],d['conf']):
                    t=str(t).strip()
                    if t and float(cf)>-1: L.append([t,(tp+h/2)/sc-20+y0,l/sc-50+xa+x0,(l+w)/sc-50+xa+x0])
                res[n]=L
            strips.append(dict(x=[xa+x0,xb+x0],passes=res))
        json.dump(dict(side=m['side'],rules=[[r[0]+x0,r[1]+x0] for r in R],strips=strips),open(f'i54/e_{p}.json','w')); print(p,m['side'],len(R),len(strips),flush=True)
