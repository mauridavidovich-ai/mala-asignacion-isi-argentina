# Censo 1963/64, "Resultados generales" (1c1963_2.pdf), cuadro 3: una jurisdiccion por doble pagina.
# Lee cada columna por separado, despues de borrar los puntos separadores de miles.
# Uso: python3 gen63.py <pagina>   -> escribe g63/r_<pagina>.json
import sys, json, re, numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as nd, pytesseract, cv2
def vrules(a,y0,y1,frac=0.3):
    b=((a[y0:y1]<150)*255).astype(np.uint8)
    o=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((90,1),np.uint8))
    s=(o>0).sum(axis=0); xs=np.where(s>frac*(y1-y0))[0]; R=[]
    for x in xs:
        if R and x-R[-1][-1]<=14: R[-1].append(x)
        else: R.append([x])
    return [(int(r[0]),int(r[-1])) for r in R]
def clean(c,hmin=17):
    b=c<150; lab,n=nd.label(b,structure=np.ones((3,3))); sl=nd.find_objects(lab); bg=int(np.median(c))
    kill=np.zeros(c.shape,bool)
    for k,s in enumerate(sl):
        hh=s[0].stop-s[0].start; ww=s[1].stop-s[1].start
        if (hh<hmin and ww<hmin+1) or hh>60: kill[s]|=(lab[s]==k+1)
    kill=nd.binary_dilation(kill,structure=np.ones((3,3)),iterations=4)
    out=c.copy(); out[kill]=bg
    return out
def read_strip(a,x0,x1,y0,y1,wl='0123456789',variants=('n','s','b'),doclean=True):
    c=a[y0:y1,max(0,x0):x1]; c=clean(c) if doclean else c; res=[]
    for v in variants:
        im=Image.fromarray(c); bg=int(np.median(c))
        pad=Image.new('L',(im.width+120,im.height+40),bg); pad.paste(im,(60,20)); sc=1.0
        if v=='s': sc=0.75; pad=pad.resize((int(pad.width*sc),int(pad.height*sc)),Image.LANCZOS)
        if v=='b': pad=pad.filter(ImageFilter.GaussianBlur(1.0))
        d=pytesseract.image_to_data(pad,lang='eng',config=f'--psm 6 -c tessedit_char_whitelist={wl}',output_type=pytesseract.Output.DICT)
        L=[]
        for t,l,tp,w,h,cf in zip(d['text'],d['left'],d['top'],d['width'],d['height'],d['conf']):
            t=str(t).strip()
            if not t or float(cf)<0: continue
            y=(tp+h/2)/sc-20+y0; xl=l/sc; xr=(l+w)/sc
            for q in L:
                if abs(q['y']-y)<14: q['t'].append((xl,xr,t)); break
            else: L.append(dict(y=y,t=[(xl,xr,t)]))
        out=[]
        for q in L:
            q['t'].sort(); out.append(dict(y=float(q['y']),s=''.join(t for _,_,t in q['t']),span=float(q['t'][-1][1]-q['t'][0][0])))
        res.append(out)
    return res
if __name__=='__main__':
    pg=int(sys.argv[1]); a=np.array(Image.open(f'g63/g-{pg}.png').convert('L')); H,W=a.shape
    y0=int(0.17*H); y1=int(0.975*H)
    vr=vrules(a,int(0.25*H),int(0.9*H))
    left=(pg%2==1)
    out=dict(pg=pg,rules=vr,cols={})
    if left:
        names=['estab','personal','obreros','hp_primarios','hp_electricos']
        vr=[r for r in vr if r[0]>0.4*W]
        if len(vr)<6: out['error']=f'reglas {vr}'
        else:
            vr=vr[-6:]
            for i,nm in enumerate(names): out['cols'][nm]=read_strip(a,vr[i][1]+3,vr[i+1][0]-3,y0,y1)
            out['codes']=read_strip(a,int(0.105*W),int(0.175*W),y0,y1,doclean=False)
    else:
        names=['estab63','e_comprada','e_producida','horas','sueldos','combustibles','materias','produccion']
        vr=[r for r in vr if r[0]<0.9*W]
        if len(vr)<8: out['error']=f'reglas {vr}'
        else:
            vr=vr[:8]
            edges=[(0,vr[0][0]-3)]+[(vr[i][1]+3,vr[i+1][0]-3) for i in range(7)]
            for nm,(x0,x1) in zip(names,edges):
                if nm in ('estab63','sueldos','combustibles','materias','produccion'): out['cols'][nm]=read_strip(a,x0,x1,y0,y1)
            out['codes']=read_strip(a,vr[7][1]+3,min(W,vr[7][1]+170),y0,y1,doclean=False)
    json.dump(out,open(f'g63/r_{pg}.json','w'))
    print(pg,'ok' if 'error' not in out else out['error'],{k:len(v[0]) for k,v in out['cols'].items()},'codigos',[q['s'] for q in out.get('codes',[[]])[0]][:25])
