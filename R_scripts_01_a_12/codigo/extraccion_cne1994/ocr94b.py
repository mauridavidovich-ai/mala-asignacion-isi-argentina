import sys, json
from PIL import Image, ImageOps, ImageFilter
import pytesseract
cfgs={"s3":dict(scale=3,bin=None,sharp=False),"s2bin":dict(scale=2,bin=150,sharp=False),"s25sharp":dict(scale=2.5,bin=None,sharp=True),"s2psm4":dict(scale=2,bin=None,sharp=False,psm=4)}
name=sys.argv[2]; c=cfgs[name]; out=[]
for pg in range(34,41):
    i=Image.open(f'c94p-{pg}.png'); w,h=i.size
    tab=i.crop((int(w*0.07),int(h*0.10),int(w*0.945),int(h*0.97)))
    tab=tab.resize((int(tab.width*c["scale"]),int(tab.height*c["scale"])),Image.LANCZOS)
    tab=ImageOps.autocontrast(tab)
    if c["sharp"]: tab=tab.filter(ImageFilter.UnsharpMask(radius=3,percent=180,threshold=2))
    if c["bin"]: tab=tab.point(lambda p: 255 if p>c["bin"] else 0)
    txt=pytesseract.image_to_string(tab,lang='eng',config=f'--psm {c.get("psm",6)} -c preserve_interword_spaces=1')
    out.append(dict(page=pg,text=txt))
json.dump(out,open(sys.argv[1],"w")); print(name,"ok")
