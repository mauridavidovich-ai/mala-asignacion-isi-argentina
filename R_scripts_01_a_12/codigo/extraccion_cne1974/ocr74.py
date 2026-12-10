import sys, json
from PIL import Image, ImageOps, ImageFilter
import pytesseract
pg, cfg = sys.argv[1], sys.argv[2]
i = Image.open(f"pg-{pg}.png"); scale = 1.0
if cfg == "s15": scale = 1.5; i = i.resize((int(i.width*1.5), int(i.height*1.5)), Image.LANCZOS)
if cfg == "bin": i = ImageOps.autocontrast(i).point(lambda p: 255 if p > 140 else 0)
if cfg == "sharp": scale = 1.25; i = i.resize((int(i.width*1.25), int(i.height*1.25)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=160, threshold=2))
d = pytesseract.image_to_data(i, lang="eng", config="--psm 6 -c tessedit_char_whitelist=0123456789.", output_type=pytesseract.Output.DICT)
out = []
for t, l, tp, w, h, c in zip(d["text"], d["left"], d["top"], d["width"], d["height"], d["conf"]):
    t = str(t).strip()
    if t and float(c) > -1: out.append([t, (l+w)/scale, (tp+h/2)/scale, l/scale])
json.dump(out, open(f"ocr_{pg}_{cfg}.json", "w"))
