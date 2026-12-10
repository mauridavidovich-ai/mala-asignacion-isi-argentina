import sys, re, json
from PIL import Image, ImageOps
import pytesseract
out=[]
for pg in range(34,41):
    i=Image.open(f'c94p-{pg}.png'); w,h=i.size
    tab=i.crop((int(w*0.07),int(h*0.10),int(w*0.945),int(h*0.97)))
    tab=ImageOps.autocontrast(tab.resize((tab.width*2,tab.height*2),Image.LANCZOS))
    txt=pytesseract.image_to_string(tab,lang='eng',config='--psm 6 -c preserve_interword_spaces=1')
    out.append(dict(page=pg,text=txt))
    print(pg,len(txt.split("\n")),file=sys.stderr)
json.dump(out,open(sys.argv[1],"w"))
