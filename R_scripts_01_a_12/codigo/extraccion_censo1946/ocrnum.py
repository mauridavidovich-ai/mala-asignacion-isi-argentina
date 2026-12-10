# Lectura optica de numeros con posicion. Uso: python3 ocrnum.py <imagen.png> <config> <salida.json>
import sys, json
from PIL import Image, ImageOps, ImageFilter
import pytesseract
src, cfg, dst = sys.argv[1], sys.argv[2], sys.argv[3]
i = Image.open(src).convert("L"); scale = 1.0
if cfg == "s15": scale = 1.5; i = i.resize((int(i.width*1.5), int(i.height*1.5)), Image.LANCZOS)
if cfg == "s07": scale = 0.75; i = i.resize((int(i.width*0.75), int(i.height*0.75)), Image.LANCZOS)
if cfg == "bin": i = ImageOps.autocontrast(i).point(lambda p: 255 if p > 140 else 0)
if cfg == "sharp": scale = 1.25; i = i.resize((int(i.width*1.25), int(i.height*1.25)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=160, threshold=2))
if cfg == "blur": i = i.filter(ImageFilter.GaussianBlur(1.2))
psm = "4" if cfg == "psm4" else "6"
d = pytesseract.image_to_data(i, lang="eng", config=f"--psm {psm} -c tessedit_char_whitelist=0123456789.", output_type=pytesseract.Output.DICT)
out = []
for t, l, tp, w, h, c in zip(d["text"], d["left"], d["top"], d["width"], d["height"], d["conf"]):
    t = str(t).strip()
    if t and float(c) > -1: out.append([t, (l+w)/scale, (tp+h/2)/scale, l/scale])
json.dump(out, open(dst, "w"))
