import os, re, hashlib
from PIL import Image
# collect pairs same as generator
base=r"Alien.Shooter.v1.22"
files=[]
for b,ds,fs in os.walk(os.path.join(base,'Text')):
    for f in fs: files.append(os.path.join(b,f))
files.append(os.path.join(base,'strings.ini'))
pairs=set()
for p in files:
    d=open(p,'rb').read(); i=0
    while i<len(d):
        c=d[i]
        if c<0x80: i+=1
        elif 0x81<=c<=0xFE and i+1<len(d):
            c2=d[i+1]
            if 0x40<=c2<=0xFE and c2!=0x7F: pairs.add(d[i:i+2]); i+=2
            else: i+=1
        else: i+=1
pairs=sorted(pairs)
# parse header table values
h=open(r"AlienShooter-NX-src\src\ui\gbk_font_glyphs.h",encoding='utf-8').read()
nums=[int(x) for x in re.findall(r'\b(?:0|[1-9]\d{0,4})\b', h[h.find('{',h.find('kGbkToGlyph'))+1:h.rfind('}')]) if int(x) <= 4096]
# This parse includes other numbers like 126,191,256,808,2048; find expected mapping by generated table values; easier parse table initializer only
start=h.find('kGbkToGlyph')
start=h.find('{',start)
end=h.find('};',start)
body=h[start+1:end]
table=[int(x) for x in re.findall(r'\d+',body)]
print('pairs',len(pairs),'header table values',len(table))
bad=0; maxframe=0
for i,pair in enumerate(pairs):
    b1,b2=pair; idx=(b1-0x81)*191+(b2-0x40)
    val=table[idx]
    if val != 256+i: bad+=1
    maxframe=max(maxframe,val)
print('mapping mismatches',bad,'max frame',maxframe)
# check font frames non-background for chinese frames 001 (frames 256..1063)
for name,cw,ch in [('001font.tga',12,17),('002font.tga',7,9),('003font.tga',5,7)]:
    im=Image.open(os.path.join(r"AlienShooter-NX-src\chinese_fonts",name)).convert('L')
    blank=0
    for i,pair in enumerate(pairs):
        frame=256+i; sx=(frame%64)*(cw+1); sy=(frame//64)*(ch+1)
        crop=im.crop((sx,sy,sx+cw,sy+ch))
        if crop.getbbox() is None: blank+=1
    print(name,'blank chinese frames',blank,'of',len(pairs))
# NRO
nro=r"AlienShooter-NX-src\output\AlienShooter.nro"
d=open(nro,'rb').read(); print('NRO',len(d),hashlib.sha256(d).hexdigest())
