# Lectura optica con posicion, sin restringir caracteres. Uso: python3 ocrtxt.py <imagen> <config> <salida> x0 y0 x1 y1 (fracciones)
import sys, json
from PIL import Image, ImageOps, ImageFilter
import pytesseract
src, cfg, dst = sys.argv[1], sys.argv[2], sys.argv[3]
x0,y0,x1,y1=[float(v) for v in sys.argv[4:8]]
i = Image.open(src).convert("L"); W,H=i.size
i=i.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); scale=1.0
if cfg == "s067": scale = 2/3; i = i.resize((int(i.width*scale), int(i.height*scale)), Image.LANCZOS)
if cfg == "s05": scale = 0.5; i = i.resize((int(i.width*scale), int(i.height*scale)), Image.LANCZOS)
if cfg == "sharp": scale = 0.8; i = i.resize((int(i.width*scale), int(i.height*scale)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=160, threshold=2))
if cfg == "bin": i = ImageOps.autocontrast(i).point(lambda p: 255 if p > 150 else 0)
if cfg == "blur": i = i.filter(ImageFilter.GaussianBlur(1.5))
lang = "spa" if cfg in ("base","blur") else "eng"
d = pytesseract.image_to_data(i, lang=lang, config="--psm 6", output_type=pytesseract.Output.DICT)
out = []
for t, l, tp, w, h, c in zip(d["text"], d["left"], d["top"], d["width"], d["height"], d["conf"]):
    t = str(t).strip()
    if t and float(c) > -1: out.append([t, (l+w)/scale+x0*W, (tp+h/2)/scale+y0*H, l/scale+x0*W])
json.dump(out, open(dst, "w"))
