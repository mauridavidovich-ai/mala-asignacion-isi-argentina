# Censo 1963/64, "Resultados generales" (1c1963_2.pdf), cuadro 3. Paso 1: lineas del cuadro, franjas y lectura base.
# Uso: python3 r63.py <pag> ...   -> g63/s_<pag>.json (reglas, franjas, lectura optica de cada franja y de los codigos)
import sys, json, os, numpy as np, cv2, re
from PIL import Image
import pytesseract, scipy.ndimage as nd
S='/tmp/claude-0/-home-claude/1409c55f-1c82-5830-93f0-93d6d3f3f813/scratchpad'
B=f'--tessdata-dir {S}/tess/best --oem 1 --psm 6'
def reglas(a,y0,y1,thr=0.22):
    b=((a[y0:y1]<150)*255).astype(np.uint8)
    v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((40,1),np.uint8))
    s=np.convolve((v>0).sum(axis=0).astype(float),np.ones(15),'same'); xs=np.where(s>thr*(y1-y0))[0]; R=[]
    for x in xs:
        if R and x-R[-1][-1]<=20: R[-1].append(x)
        else: R.append([x])
    return [(int(r[0]),int(r[-1])) for r in R], v
def limpiar(c):
    """borra separadores de miles (componentes chicas) y restos de lineas, con su halo"""
    b=c<150; lab,n=nd.label(b,structure=np.ones((3,3))); bg=int(np.median(c)); kill=np.zeros(c.shape,bool)
    for k,s in enumerate(nd.find_objects(lab)):
        hh=s[0].stop-s[0].start; ww=s[1].stop-s[1].start
        if (hh<16 and ww<17) or hh>60: kill[s]|=(lab[s]==k+1)
    kill=nd.binary_dilation(kill,structure=np.ones((3,3)),iterations=4); out=c.copy(); out[kill]=bg
    return out
def leer(img,cfg,y0,x0,sc=1.0):
    im=Image.fromarray(img); pad=Image.new('L',(im.width+120,im.height+40),int(np.median(img))); pad.paste(im,(60,20))
    if sc!=1.0: pad=pad.resize((int(pad.width*sc),int(pad.height*sc)),Image.LANCZOS)
    d=pytesseract.image_to_data(pad,lang='eng',config=cfg,output_type=pytesseract.Output.DICT); L=[]
    for t,l,tp,w,h,cf in zip(d['text'],d['left'],d['top'],d['width'],d['height'],d['conf']):
        t=str(t).strip()
        if t and float(cf)>-1: L.append([t,(tp+h/2)/sc-20+y0,l/sc-60+x0,(l+w)/sc-60+x0])
    return L
if __name__=='__main__':
    for p in sys.argv[1:]:
        p=int(p)
        if os.path.exists(f'g63/s_{p}.json'): continue
        a=np.array(Image.open(f'g63/g-{p}.png').convert('L')); H,W=a.shape; left=(p%2==1)
        y0,y1=int(0.20*H),int(0.975*H)
        R,v=reglas(a,int(0.25*H),int(0.92*H))
        if left: R=[r for r in R if r[0]>0.42*W]; names=['estab','personal','obreros','hp_primarios','hp_electricos']
        else: R=[r for r in R if r[0]<0.93*W]; names=['estab63','e_comprada','e_producida','horas','sueldos','combustibles','materias','produccion']
        out=dict(p=p,left=left,rules=R,y0=y0,y1=y1,strips={})
        if left:
            if len(R)>=6: R=R[:6]; edges=[(R[i][1]+4,R[i+1][0]-4) for i in range(5)]
            elif len(R)==5: edges=[(R[i][1]+4,R[i+1][0]-4) for i in range(4)]+[(R[4][1]+4,min(W-2,R[4][1]+280))]
            else: edges=[]
            code=(int(0.105*W),int(0.185*W))
        else:
            if len(R)>=9: R=R[-9:]
            if len(R)==8: edges=[(max(0,R[0][0]-200),R[0][0]-4)]+[(R[i][1]+4,R[i+1][0]-4) for i in range(7)]; code=(R[7][1]+4,min(W,R[7][1]+150))
            elif len(R)==9: edges=[(R[i][1]+4,R[i+1][0]-4) for i in range(8)]; code=(R[8][1]+4,min(W,R[8][1]+150))
            else: edges=[]; code=(int(0.84*W),int(0.9*W))
        out['ok']=len(edges)==len(names)
        vm=cv2.dilate(v,np.ones((1,5),np.uint8)); a2=a.copy(); a2[int(0.25*H):int(0.92*H)][vm>0]=int(np.median(a))
        for nm,(xa,xb) in zip(names,edges):
            if nm in ('e_comprada','e_producida','horas'): continue
            c=limpiar(a2[y0:y1,xa:xb])
            out['strips'][nm]=dict(x=[int(xa),int(xb)],tess=leer(c,B+' -c tessedit_char_whitelist=0123456789',y0,xa))
        cc=a2[y0:y1,code[0]:code[1]]
        out['codes']=leer(cc,B+' -c tessedit_char_whitelist=0123456789',y0,code[0]); out['codex']=[int(code[0]),int(code[1])]
        json.dump(out,open(f'g63/s_{p}.json','w')); print(p,'izq' if left else 'der',len(R),out['ok'],[t[0] for t in sorted(out['codes'],key=lambda z:z[1])][:24],flush=True)
